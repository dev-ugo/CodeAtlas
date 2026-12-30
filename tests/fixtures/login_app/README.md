# Login App Fixture

Minimal Python application used by CodeAtlas automated tests to exercise offline indexing, code lookup, and citation checks.

## Layout

- `auth/passwords.py`: password hashing and `verify_password` helper.
- `api/login.py`: `handle_login` entry point checking user credentials.
- `tests/test_login.py`: unit tests covering failed and successful logins.

## Running tests

```sh
python -m unittest discover -s tests -t .
```
