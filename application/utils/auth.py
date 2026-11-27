from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_hash(plain_str: str, hashed_str: str) -> bool:
    """Verify a hash against a plain string.

    Args:
        plain_str: The plain string.
        hashed_str: The hashed string.

    Returns:
        True if the hash matches the plain string, False otherwise.
    """
    return pwd_context.verify(plain_str, hashed_str)
