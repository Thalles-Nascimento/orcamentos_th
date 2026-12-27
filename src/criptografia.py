import bcrypt as bc

limite = 72


# --- Hash password with bcrypt ---
def hash_bcrypt(password):
    if not password or len(password.encode("utf-8")) > limite:
        raise ValueError("Senha está fora do padrão ou vazia.")

    salt = bc.gensalt()

    hashed_password = bc.hashpw(password=password.encode("utf-8"), salt=salt)

    return hashed_password.decode("utf-8")


def verificarHash(password: str, hash: str) -> bool:
    if not password or len(password.encode("utf-8")) > limite:
        raise ValueError("Senha está fora do padrão ou vazia.")

    return bc.checkpw(password.encode("utf-8"), hash.encode("utf-8"))
