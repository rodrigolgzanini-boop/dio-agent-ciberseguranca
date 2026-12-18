"""Dados descartáveis. Não há serviço de rede nem banco em disco."""
import hashlib
import hmac
import secrets
import sqlite3


def _resumo(senha, sal):
    return hashlib.scrypt(senha.encode("utf-8"), salt=sal, n=2**14, r=8, p=1)


def criar_banco():
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE contas (nome TEXT PRIMARY KEY, sal BLOB, resumo BLOB)")
    for nome, senha in (("Ana", "exemplo-ana"), ("D'Ávila", "aula-local")):
        sal = secrets.token_bytes(16)
        banco.execute(
            "INSERT INTO contas VALUES (?, ?, ?)",
            (nome, sal, _resumo(senha, sal)),
        )
    banco.commit()
    return banco


def conferir(registro, senha):
    if registro is None:
        return False
    sal, esperado = registro
    return hmac.compare_digest(_resumo(senha, sal), esperado)
