from sqlalchemy import select

from src.database.db_models import Usuario


def test_criar_usuario(session):
    novo_usuario = Usuario(
        nome="Thalles", email="thalles@gmail.com", senha="senha123"
    )

    session.add(novo_usuario)
    session.commit()

    user = session.scalar(select(Usuario).where(Usuario.nome == "Thalles"))

    assert user.nome == "Thalles"
