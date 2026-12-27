from dataclasses import asdict

from sqlalchemy import select

from src.database.db_models import Usuario


def test_criar_usuario(session, mock_db_time):
    with mock_db_time(model=Usuario) as time:
        novo_usuario = Usuario(
            nome="Thalles", email="thalles@gmail.com", senha="senha123"
        )

        session.add(novo_usuario)
        session.commit()

        user = session.scalar(select(Usuario).where(Usuario.nome == "Thalles"))

        assert asdict(user) == {
            "id": 1,
            "nome": "Thalles",
            "email": "thalles@gmail.com",
            "senha": "senha123",
            "created_at": time,
        }
