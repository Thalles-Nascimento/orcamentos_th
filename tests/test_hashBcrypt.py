import pytest

import src.criptografia as crypto


def test_gerar_hash_formato_e_diferenca_da_senha():
    senha = "MinhaSenhaForte123!"
    hashed = crypto.hash_bcrypt(senha)

    assert isinstance(hashed, str)
    assert hashed != senha
    assert hashed.startswith(("$2b$", "$2a$"))


def test_gerar_hash_diferentes():
    senha = "MinhaSenhaForte123!"
    hashed1 = crypto.hash_bcrypt(senha)
    hashed2 = crypto.hash_bcrypt(senha)

    assert hashed1 != hashed2


def test_verificar_hash_corretamente():
    senha = "MinhaSenhaForte123!"
    hashed = crypto.hash_bcrypt(senha)

    assert crypto.verificarHash(senha, hashed) is True
    assert crypto.verificarHash("SenhaErrada", hashed) is False


def test_gerar_hash_senha_vazia_levanta_erro():
    with pytest.raises(
        ValueError, match="Senha está fora do padrão ou vazia."
    ):
        crypto.hash_bcrypt("")


def test_nao_gerar_hash_acima_de_72_bytes():
    # Outras formas de testar são:
    # 1. crypto.hash_bcrypt("é" * 37)
    # 2. crypto.hash_bcrypt("a" * 73)
    with pytest.raises(
        ValueError, match="Senha está fora do padrão ou vazia."
    ):
        crypto.hash_bcrypt(
            "4k2vbZoD8w8bxASx8mGHVAAcoF3IV3sAsvrpS0ucrmehuM4QdlnD5o77HsHFqbd9N81WsBrse"
        )


def test_verificar_hash_senha_vazia_levanta_erro():
    with pytest.raises(
        ValueError, match="Senha está fora do padrão ou vazia."
    ):
        crypto.verificarHash("", "hash_invalido")
