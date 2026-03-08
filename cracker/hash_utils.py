import hashlib
import bcrypt


def generate_hash(password: str, algorithm: str = "sha256") -> str:
    password_bytes = password.encode()

    if algorithm == "md5":
        return hashlib.md5(password_bytes).hexdigest()

    elif algorithm == "sha1":
        return hashlib.sha1(password_bytes).hexdigest()

    elif algorithm == "sha256":
        return hashlib.sha256(password_bytes).hexdigest()

    elif algorithm == "bcrypt":
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode()

    else:
        raise ValueError("Unsupported hash algorithm")


def detect_hash_type(hash_value: str) -> str:
    hash_value = hash_value.strip()

    if hash_value.startswith("$2a$") or hash_value.startswith("$2b$") or hash_value.startswith("$2y$"):
        return "bcrypt"

    if len(hash_value) == 32:
        return "md5"

    if len(hash_value) == 40:
        return "sha1"

    if len(hash_value) == 64:
        return "sha256"

    raise ValueError("Unable to detect hash type automatically.")