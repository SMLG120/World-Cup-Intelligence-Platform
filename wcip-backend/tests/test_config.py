"""Config normalization tests."""
from app.core.config import Settings


def test_postgres_scheme_pinned_to_psycopg2():
    s = Settings(DATABASE_URL="postgres://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg2://user:pass@host:5432/db"


def test_bare_postgresql_scheme_pinned_to_psycopg2():
    # SQLAlchemy 2.1 defaults a bare postgresql:// to psycopg 3 (not installed).
    s = Settings(DATABASE_URL="postgresql://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg2://user:pass@host:5432/db"


def test_explicit_psycopg2_url_left_unchanged():
    s = Settings(DATABASE_URL="postgresql+psycopg2://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg2://user:pass@host:5432/db"


def test_database_urls_resolve_to_installed_driver():
    from sqlalchemy import create_engine
    for url in ("postgres://u:p@h/db", "postgresql://u:p@h/db", "postgresql+psycopg://u:p@h/db"):
        engine = create_engine(Settings(DATABASE_URL=url).DATABASE_URL)
        assert engine.dialect.driver == "psycopg2"


def test_psycopg3_dialect_mapped_to_installed_psycopg2():
    s = Settings(DATABASE_URL="postgresql+psycopg://user:pass@host:5432/db")
    assert s.DATABASE_URL == "postgresql+psycopg2://user:pass@host:5432/db"


def test_sqlite_url_left_unchanged():
    s = Settings(DATABASE_URL="sqlite:///./wcip.db")
    assert s.DATABASE_URL == "sqlite:///./wcip.db"
    assert s.is_sqlite is True
