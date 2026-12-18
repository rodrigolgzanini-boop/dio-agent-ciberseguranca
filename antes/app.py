"""Exemplo inseguro para leitura e comparação no laboratório em memória."""
from laboratorio import conferir


def login(banco, nome, senha):
    consulta = "SELECT sal, resumo FROM contas WHERE nome = '" + nome + "'"
    registro = banco.execute(consulta).fetchone()
    return conferir(registro, senha)

