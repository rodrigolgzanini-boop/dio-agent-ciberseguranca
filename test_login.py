"""Testes locais de comportamento e da fronteira entre SQL e dados."""
import sqlite3
import unittest
from unittest.mock import Mock

import app
from antes import app as antes
from laboratorio import criar_banco


class LoginLocal(unittest.TestCase):
    def setUp(self):
        self.banco = criar_banco()
        self.addCleanup(self.banco.close)

    def test_antes_e_depois_nome_simples(self):
        for versao in (antes, app):
            self.assertTrue(versao.login(self.banco, "Ana", "exemplo-ana"))

    def test_antes_apostrofo_provoca_erro(self):
        with self.assertRaises(sqlite3.OperationalError):
            antes.login(self.banco, "D'Ávila", "aula-local")

    def test_depois_apostrofo_e_aceito(self):
        self.assertTrue(app.login(self.banco, "D'Ávila", "aula-local"))

    def test_senha_incorreta(self):
        self.assertFalse(app.login(self.banco, "D'Ávila", "outra"))

    def test_senhas_nao_se_confundem_entre_contas(self):
        self.assertFalse(app.login(self.banco, "Ana", "aula-local"))
        self.assertFalse(app.login(self.banco, "D'Ávila", "exemplo-ana"))

    def test_conta_desconhecida(self):
        self.assertFalse(app.login(self.banco, "Bia", "aula-local"))

    def test_campos_vazios(self):
        self.assertFalse(app.login(self.banco, "", ""))
        self.assertFalse(app.login(self.banco, "Ana", ""))

    def test_sql_constante_e_parametro_separado(self):
        espiao = Mock(wraps=self.banco)
        for nome in ("Ana", "D'Ávila"):
            app.login(espiao, nome, "incorreta")
            espiao.execute.assert_called_with(
                "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
            )

    def test_login_preserva_dados(self):
        def estado():
            return self.banco.execute("SELECT * FROM contas ORDER BY nome").fetchall()

        inicio = estado()
        app.login(self.banco, "Ana", "exemplo-ana")
        app.login(self.banco, "D'Ávila", "outra")
        self.assertEqual(inicio, estado())


if __name__ == "__main__":
    unittest.main()
