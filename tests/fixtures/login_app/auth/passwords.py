import hashlib
import hmac


def hash_password(password: str) -> str:
    """Return a hex-encoded SHA-256 digest for the given password."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_password(plain_password: str, stored_hash: str) -> bool:
    """Return True when the plain-text password matches the stored digest."""
    candidate_hash = hash_password(plain_password)
    return hmac.compare_digest(candidate_hash, stored_hash)
