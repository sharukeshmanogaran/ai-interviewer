import base64
from contextlib import contextmanager
import hashlib
import hmac
import os
import re
import secrets
import sqlite3
from pathlib import Path
from typing import Dict, Iterator, Optional


PBKDF2_ITERATIONS = 600_000
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
DEFAULT_DATABASE = Path(__file__).parent / "data" / "accounts.sqlite3"
_DUMMY_SALT = b"ai-interviewer-auth-dummy"
_DUMMY_DIGEST = hashlib.pbkdf2_hmac(
    "sha256", b"not-a-real-account", _DUMMY_SALT, PBKDF2_ITERATIONS, dklen=32
)
DUMMY_PASSWORD_HASH = "pbkdf2_sha256${}${}${}".format(
    PBKDF2_ITERATIONS,
    base64.urlsafe_b64encode(_DUMMY_SALT).decode("ascii"),
    base64.urlsafe_b64encode(_DUMMY_DIGEST).decode("ascii"),
)


class AccountError(ValueError):
    pass


class EmailAlreadyRegistered(AccountError):
    pass


class AccountStore:
    """Persistent local accounts; passwords are stored only as salted hashes."""

    def __init__(self, database_path: Optional[str] = None) -> None:
        configured_path = database_path or os.getenv("AUTH_DB_PATH")
        self.database_path = Path(configured_path).expanduser() if configured_path else DEFAULT_DATABASE
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.database_path, timeout=10)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA busy_timeout = 10000")
        try:
            yield connection
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            connection.close()

    def _initialize(self) -> None:
        with self._connect() as connection:
            connection.execute(
                """CREATE TABLE IF NOT EXISTS accounts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    display_name TEXT NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )"""
            )

    @staticmethod
    def _normalize_email(email: str) -> str:
        normalized = email.strip().casefold()
        if len(normalized) > 254 or not EMAIL_PATTERN.fullmatch(normalized):
            raise AccountError("Enter a valid email address.")
        return normalized

    @staticmethod
    def _hash_password(password: str) -> str:
        salt = secrets.token_bytes(16)
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            PBKDF2_ITERATIONS,
            dklen=32,
        )
        salt_text = base64.urlsafe_b64encode(salt).decode("ascii")
        digest_text = base64.urlsafe_b64encode(digest).decode("ascii")
        return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${salt_text}${digest_text}"

    @staticmethod
    def _verify_password(password: str, stored_hash: str) -> bool:
        try:
            algorithm, rounds_text, salt_text, expected_text = stored_hash.split("$", 3)
            rounds = int(rounds_text)
            if algorithm != "pbkdf2_sha256" or not 100_000 <= rounds <= 2_000_000:
                return False
            salt = base64.urlsafe_b64decode(salt_text.encode("ascii"))
            expected = base64.urlsafe_b64decode(expected_text.encode("ascii"))
        except (ValueError, TypeError):
            return False

        actual = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), salt, rounds, dklen=len(expected)
        )
        return hmac.compare_digest(actual, expected)

    def create_account(self, display_name: str, email: str, password: str) -> Dict[str, str]:
        name = display_name.strip()
        normalized_email = self._normalize_email(email)
        if not name or len(name) > 100:
            raise AccountError("Enter a name of 1 to 100 characters.")
        if len(password) < 10:
            raise AccountError("Use a password with at least 10 characters.")
        if len(password) > 128:
            raise AccountError("Password must be 128 characters or fewer.")

        password_hash = self._hash_password(password)
        try:
            with self._connect() as connection:
                connection.execute(
                    "INSERT INTO accounts (email, display_name, password_hash) VALUES (?, ?, ?)",
                    (normalized_email, name, password_hash),
                )
        except sqlite3.IntegrityError as exc:
            raise EmailAlreadyRegistered("An account with this email already exists.") from exc

        return {"email": normalized_email, "display_name": name}

    def authenticate(self, email: str, password: str) -> Optional[Dict[str, str]]:
        try:
            normalized_email = self._normalize_email(email)
        except AccountError:
            normalized_email = ""

        with self._connect() as connection:
            row = connection.execute(
                "SELECT email, display_name, password_hash FROM accounts WHERE email = ?",
                (normalized_email,),
            ).fetchone()

        stored_hash = row["password_hash"] if row else DUMMY_PASSWORD_HASH
        valid_password = self._verify_password(password, stored_hash)
        if not row or not valid_password:
            return None

        return {"email": row["email"], "display_name": row["display_name"]}