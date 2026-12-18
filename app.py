"""Login fictício. O usuário é um valor da consulta, nunca parte do SQL."""
from laboratorio import conferir, criar_banco


def login(banco, nome, senha):
    registro = banco.execute(
        "SELECT sal, resumo FROM contas WHERE nome = ?", (nome,)
    ).fetchone()
    return conferir(registro, senha)


if __name__ == "__main__":
    from contextlib import closing

    with closing(criar_banco()) as banco:
        print("Nome com apóstrofo aceito:", login(banco, "D'Ávila", "aula-local"))
        print("Senha incorreta aceita:", login(banco, "D'Ávila", "incorreta"))

