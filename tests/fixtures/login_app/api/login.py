from auth.passwords import hash_password, verify_password

USERS: dict[str, str] = {
    "alice": hash_password("secret123"),
}


def handle_login(username: str, password: str) -> tuple[int, dict[str, str]]:
    """Authenticate a user and return an HTTP-like (status_code, payload) pair."""
    stored_hash = USERS.get(username)
    if stored_hash is None:
        return 401, {"error": "Invalid credentials"}

    if not verify_password(password, stored_hash):
        return 401, {"error": "Invalid credentials"}

    return 200, {"message": "Login successful", "user": username}
