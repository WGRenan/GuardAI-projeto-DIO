"""Autenticação local com SQLite e senhas armazenadas com scrypt.

A tabela usuarios deve conter: username TEXT UNIQUE NOT NULL e
password_hash TEXT NOT NULL. Nunca grave a senha original.
"""

import base64
import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_SALT_BYTES = 16
_HASH_BYTES = 32
_MAX_PASSWORD_BYTES = 1024
_DUMMY_SALT = b"\x00" * _SALT_BYTES


def _senha_em_bytes(senha: object) -> bytes:
    """Valida e codifica uma senha sem deixar Unicode inválido escapar."""
    if not isinstance(senha, str) or not senha:
        raise ValueError("A senha deve ser uma string não vazia.")
    try:
        senha_bytes = senha.encode("utf-8")
    except UnicodeEncodeError as erro:
        raise ValueError("A senha contém caracteres Unicode inválidos.") from erro
    if len(senha_bytes) > _MAX_PASSWORD_BYTES:
        raise ValueError("A senha excede o limite permitido.")
    return senha_bytes


def _scrypt(senha_bytes: bytes, salt: bytes) -> bytes:
    return hashlib.scrypt(
        senha_bytes,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_HASH_BYTES,
    )


def criar_hash_senha(senha: str) -> str:
    """Gera o valor a persistir em usuarios.password_hash."""
    senha_bytes = _senha_em_bytes(senha)

    salt = os.urandom(_SALT_BYTES)
    digest = _scrypt(senha_bytes, salt)
    salt_b64 = base64.urlsafe_b64encode(salt).decode("ascii")
    digest_b64 = base64.urlsafe_b64encode(digest).decode("ascii")
    return f"scrypt$v1${salt_b64}${digest_b64}"


def _verificar_hash(senha: str, valor: object) -> bool:
    try:
        senha_bytes = _senha_em_bytes(senha)
    except ValueError:
        return False

    try:
        algoritmo, versao, salt_b64, digest_b64 = valor.split("$")
        if algoritmo != "scrypt" or versao != "v1":
            raise ValueError("Formato de hash não suportado")
        salt = base64.b64decode(salt_b64, altchars=b"-_", validate=True)
        esperado = base64.b64decode(digest_b64, altchars=b"-_", validate=True)
        if len(salt) != _SALT_BYTES or len(esperado) != _HASH_BYTES:
            raise ValueError("Tamanho de hash inválido")
    except (AttributeError, TypeError, ValueError):
        # Mantém um custo de hash semelhante quando a conta/hash não existe.
        hmac.compare_digest(_scrypt(senha_bytes, _DUMMY_SALT), b"\x00" * _HASH_BYTES)
        return False

    calculado = _scrypt(senha_bytes, salt)
    return hmac.compare_digest(calculado, esperado)


def fazer_login(
    usuario: str,
    senha: str,
    caminho_banco: str = "banco_de_dados.db",
) -> bool:
    """Retorna True somente se usuário e senha forem válidos."""
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > 256
    ):
        return False

    try:
        _senha_em_bytes(senha)
    except ValueError:
        return False

    try:
        with closing(sqlite3.connect(caminho_banco, timeout=5)) as conexao:
            registro = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
                (usuario,),
            ).fetchone()
    except sqlite3.Error:
        # Não autentica em caso de erro de banco; o chamador pode registrar
        # o problema sem incluir senha ou outros segredos no log.
        return False

    hash_salvo = registro[0] if registro else None
    return _verificar_hash(senha, hash_salvo)
