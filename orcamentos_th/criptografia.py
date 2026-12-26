import bcrypt as bc


# --- Hash password with bcrypt ---
def hash_bcrypt(password):
    if not password:
        raise ValueError("A senha não pode ser vazia.")

    # The salt password
    salt = bc.gensalt()

    # Hash the password with the generated salt
    hashed_password = bc.hashpw(password=password.encode("utf-8"), salt=salt)

    return hashed_password.decode("utf-8")


def verificarHash(senha: str, hash: str) -> bool:
    return bc.checkpw(senha.encode("utf-8"), hash.encode("utf-8"))
