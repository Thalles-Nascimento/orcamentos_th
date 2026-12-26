from streamlit.testing.v1 import AppTest


def test_login_success():
    at = AppTest.from_file("../orcamentos_th/main.py").run()
    assert not at.exception

    at.text_input("username").input("Teste").run()
    at.text_input("password").input("MinhaSenha123").run()

    assert at.success[0].value == "Login realizado com sucesso!"
