from app.core.config import Settings


def test_database_url_is_optional_for_api_startup():
    settings = Settings(_env_file=None)
    assert settings.database_url is None


def test_database_url_can_be_supplied():
    settings = Settings(
        _env_file=None,
        database_url="postgresql+asyncpg://user:pass@localhost:5432/campusask",
    )
    assert settings.database_url.startswith("postgresql+asyncpg://")
