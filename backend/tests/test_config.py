"""Settings read from the environment."""

import pytest

from app.config import database_url
from app.extensions import db


@pytest.mark.parametrize(
    ("given", "expected"),
    [
        # Neon / Render style
        ("postgres://u:p@host/db?sslmode=require", "postgresql+psycopg://u:p@host/db?sslmode=require"),
        ("postgresql://u:p@host:5432/db", "postgresql+psycopg://u:p@host:5432/db"),
        # Already right (local .env)
        ("postgresql+psycopg://u:p@localhost:5434/db", "postgresql+psycopg://u:p@localhost:5434/db"),
        # Not set
        (None, None),
        ("", ""),
    ],
)
def test_database_url_names_the_psycopg_driver(given, expected):
    assert database_url(given) == expected


def test_connections_suit_a_pooler(app):
    """Small pool per server, and no automatic prepared statements."""
    with app.app_context():
        engine = db.engine
        assert engine.pool.size() == 2
        with engine.connect() as connection:
            assert connection.connection.driver_connection.prepare_threshold is None
