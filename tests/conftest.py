import sys
from pathlib import Path

import pytest

# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import database.db as db_module
from database.db import Database


@pytest.fixture
def db(tmp_path, monkeypatch):
    test_database_path = tmp_path / "test_shopping.db"

    monkeypatch.setattr(
        db_module,
        "DATABASE_PATH",
        test_database_path
    )

    database = Database()
    database.initialize_database()
    database.initialize_personalities()

    return database