"""Tests for config module.

These tests verify that the Settings class correctly loads configuration
from environment variables with the WHOOP_ prefix, provides sensible defaults,
and constructs valid database URLs.

The config module uses pydantic-settings which reads environment variables
and .env files automatically. Testing requires isolating from the real
environment to ensure predictable, reproducible results.
"""
import os
from pathlib import Path
from unittest.mock import patch

import pytest

from whoop_scraper.config import Settings, get_default_token_path, get_settings


class TestSettingsDefaults:
    """Test default values when no environment variables are set.

    These tests verify that the Settings class provides sensible defaults
    for local development when no WHOOP_ environment variables are configured.
    This is important for new developers who haven't set up their environment yet.
    """

    @pytest.fixture(autouse=True)
    def clean_environment(self):
        """Remove all WHOOP_ environment variables before each test.

        This ensures tests don't pick up values from the actual environment
        or from previous tests. We also need to clear any .env file loading
        by patching the environment completely.
        """
        # Get list of all WHOOP_ env vars to remove
        whoop_vars = {k: v for k, v in os.environ.items() if k.startswith("WHOOP_")}
        with patch.dict(os.environ, {}, clear=False):
            # Remove all WHOOP_ vars
            for key in whoop_vars:
                os.environ.pop(key, None)
            yield

    def test_default_db_host(self):
        """Default database host should be localhost for local development."""
        settings = Settings(_env_file=None)
        assert settings.db_host == "localhost"

    def test_default_db_port(self):
        """Default database port should be 5432 (standard PostgreSQL port)."""
        settings = Settings(_env_file=None)
        assert settings.db_port == 5432

    def test_default_db_name(self):
        """Default database name should be 'health'."""
        settings = Settings(_env_file=None)
        assert settings.db_name == "health"

    def test_default_db_user(self):
        """Default database user should be 'health'."""
        settings = Settings(_env_file=None)
        assert settings.db_user == "health"

    def test_default_db_password(self):
        """Default database password should be empty string."""
        settings = Settings(_env_file=None)
        assert settings.db_password == ""

    def test_default_scrape_days(self):
        """Default scrape_days should be 7 for a week of data."""
        settings = Settings(_env_file=None)
        assert settings.scrape_days == 7

    def test_default_client_id(self):
        """Default client_id should be empty string (must be provided)."""
        settings = Settings(_env_file=None)
        assert settings.client_id == ""

    def test_default_client_secret(self):
        """Default client_secret should be empty string (must be provided)."""
        settings = Settings(_env_file=None)
        assert settings.client_secret == ""

    def test_default_access_token(self):
        """Default access_token should be empty string."""
        settings = Settings(_env_file=None)
        assert settings.access_token == ""

    def test_default_refresh_token(self):
        """Default refresh_token should be empty string."""
        settings = Settings(_env_file=None)
        assert settings.refresh_token == ""

    def test_default_token_path(self):
        """Default token_path should be empty string (uses get_default_token_path)."""
        settings = Settings(_env_file=None)
        assert settings.token_path == ""

    def test_default_encryption_key(self):
        """Default encryption_key should be empty string."""
        settings = Settings(_env_file=None)
        assert settings.encryption_key == ""


class TestEnvironmentVariableLoading:
    """Test that Settings correctly loads values from WHOOP_ prefixed env vars.

    Pydantic-settings uses the env_prefix setting to map environment variables
    to Settings fields. WHOOP_DB_HOST maps to db_host, etc.
    """

    def test_client_id_from_env(self):
        """WHOOP_CLIENT_ID should populate client_id field."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "my-test-client-id"}):
            settings = Settings(_env_file=None)
            assert settings.client_id == "my-test-client-id"

    def test_client_secret_from_env(self):
        """WHOOP_CLIENT_SECRET should populate client_secret field."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_SECRET": "super-secret"}):
            settings = Settings(_env_file=None)
            assert settings.client_secret == "super-secret"

    def test_db_host_from_env(self):
        """WHOOP_DB_HOST should populate db_host field."""
        with patch.dict(os.environ, {"WHOOP_DB_HOST": "db.example.com"}):
            settings = Settings(_env_file=None)
            assert settings.db_host == "db.example.com"

    def test_db_port_from_env(self):
        """WHOOP_DB_PORT should populate db_port field as integer."""
        with patch.dict(os.environ, {"WHOOP_DB_PORT": "5433"}):
            settings = Settings(_env_file=None)
            assert settings.db_port == 5433
            assert isinstance(settings.db_port, int)

    def test_db_name_from_env(self):
        """WHOOP_DB_NAME should populate db_name field."""
        with patch.dict(os.environ, {"WHOOP_DB_NAME": "whoop_data"}):
            settings = Settings(_env_file=None)
            assert settings.db_name == "whoop_data"

    def test_db_user_from_env(self):
        """WHOOP_DB_USER should populate db_user field."""
        with patch.dict(os.environ, {"WHOOP_DB_USER": "whoop_admin"}):
            settings = Settings(_env_file=None)
            assert settings.db_user == "whoop_admin"

    def test_db_password_from_env(self):
        """WHOOP_DB_PASSWORD should populate db_password field."""
        with patch.dict(os.environ, {"WHOOP_DB_PASSWORD": "secret123"}):
            settings = Settings(_env_file=None)
            assert settings.db_password == "secret123"

    def test_scrape_days_from_env(self):
        """WHOOP_SCRAPE_DAYS should populate scrape_days field as integer."""
        with patch.dict(os.environ, {"WHOOP_SCRAPE_DAYS": "30"}):
            settings = Settings(_env_file=None)
            assert settings.scrape_days == 30
            assert isinstance(settings.scrape_days, int)

    def test_access_token_from_env(self):
        """WHOOP_ACCESS_TOKEN should populate access_token for containerized deployments."""
        with patch.dict(os.environ, {"WHOOP_ACCESS_TOKEN": "test-access-token"}):
            settings = Settings(_env_file=None)
            assert settings.access_token == "test-access-token"

    def test_refresh_token_from_env(self):
        """WHOOP_REFRESH_TOKEN should populate refresh_token for containerized deployments."""
        with patch.dict(os.environ, {"WHOOP_REFRESH_TOKEN": "test-refresh-token"}):
            settings = Settings(_env_file=None)
            assert settings.refresh_token == "test-refresh-token"

    def test_token_path_from_env(self):
        """WHOOP_TOKEN_PATH should populate token_path field."""
        with patch.dict(os.environ, {"WHOOP_TOKEN_PATH": "/custom/path/tokens.json"}):
            settings = Settings(_env_file=None)
            assert settings.token_path == "/custom/path/tokens.json"

    def test_encryption_key_from_env(self):
        """WHOOP_ENCRYPTION_KEY should populate encryption_key field."""
        with patch.dict(os.environ, {"WHOOP_ENCRYPTION_KEY": "fernet-key-here"}):
            settings = Settings(_env_file=None)
            assert settings.encryption_key == "fernet-key-here"

    def test_multiple_env_vars(self):
        """Multiple environment variables should be loaded correctly together."""
        env_vars = {
            "WHOOP_CLIENT_ID": "multi-test-id",
            "WHOOP_CLIENT_SECRET": "multi-test-secret",
            "WHOOP_DB_HOST": "multi.db.com",
            "WHOOP_DB_PORT": "5434",
            "WHOOP_SCRAPE_DAYS": "14",
        }
        with patch.dict(os.environ, env_vars):
            settings = Settings(_env_file=None)
            assert settings.client_id == "multi-test-id"
            assert settings.client_secret == "multi-test-secret"
            assert settings.db_host == "multi.db.com"
            assert settings.db_port == 5434
            assert settings.scrape_days == 14


class TestDatabaseUrlProperty:
    """Test the database_url property which constructs PostgreSQL connection URLs.

    The database_url property combines db_user, db_password, db_host, db_port,
    and db_name into a valid PostgreSQL connection string.
    """

    def test_database_url_with_defaults(self):
        """Database URL with default settings should point to localhost."""
        settings = Settings(_env_file=None)
        expected = "postgresql://health:@localhost:5432/health"
        assert settings.database_url == expected

    def test_database_url_with_password(self):
        """Database URL should include password when set."""
        with patch.dict(os.environ, {"WHOOP_DB_PASSWORD": "mypassword"}):
            settings = Settings(_env_file=None)
            expected = "postgresql://health:mypassword@localhost:5432/health"
            assert settings.database_url == expected

    def test_database_url_with_custom_host(self):
        """Database URL should use custom host when set."""
        with patch.dict(os.environ, {"WHOOP_DB_HOST": "postgres.example.com"}):
            settings = Settings(_env_file=None)
            expected = "postgresql://health:@postgres.example.com:5432/health"
            assert settings.database_url == expected

    def test_database_url_with_custom_port(self):
        """Database URL should use custom port when set."""
        with patch.dict(os.environ, {"WHOOP_DB_PORT": "5433"}):
            settings = Settings(_env_file=None)
            expected = "postgresql://health:@localhost:5433/health"
            assert settings.database_url == expected

    def test_database_url_with_custom_user(self):
        """Database URL should use custom user when set."""
        with patch.dict(os.environ, {"WHOOP_DB_USER": "admin"}):
            settings = Settings(_env_file=None)
            expected = "postgresql://admin:@localhost:5432/health"
            assert settings.database_url == expected

    def test_database_url_with_custom_name(self):
        """Database URL should use custom database name when set."""
        with patch.dict(os.environ, {"WHOOP_DB_NAME": "whoop_metrics"}):
            settings = Settings(_env_file=None)
            expected = "postgresql://health:@localhost:5432/whoop_metrics"
            assert settings.database_url == expected

    def test_database_url_fully_custom(self):
        """Database URL should construct correctly with all custom values."""
        env_vars = {
            "WHOOP_DB_USER": "whoopuser",
            "WHOOP_DB_PASSWORD": "whooppass",
            "WHOOP_DB_HOST": "db.whoop.local",
            "WHOOP_DB_PORT": "5435",
            "WHOOP_DB_NAME": "whoopdata",
        }
        with patch.dict(os.environ, env_vars):
            settings = Settings(_env_file=None)
            expected = "postgresql://whoopuser:whooppass@db.whoop.local:5435/whoopdata"
            assert settings.database_url == expected

    def test_database_url_is_property(self):
        """database_url should be a property that computes on access."""
        settings = Settings(_env_file=None)
        # Access it multiple times - should always return fresh computation
        url1 = settings.database_url
        url2 = settings.database_url
        assert url1 == url2
        assert isinstance(url1, str)


class TestGetDefaultTokenPath:
    """Test the get_default_token_path function.

    This function returns the default location for storing OAuth tokens,
    which is ~/.config/whoop-scraper/tokens.json following XDG conventions.
    """

    def test_returns_string(self):
        """get_default_token_path should return a string."""
        result = get_default_token_path()
        assert isinstance(result, str)

    def test_path_in_config_directory(self):
        """Token path should be in ~/.config/whoop-scraper/ directory."""
        result = get_default_token_path()
        assert ".config" in result
        assert "whoop-scraper" in result

    def test_path_ends_with_tokens_json(self):
        """Token path should end with tokens.json filename."""
        result = get_default_token_path()
        assert result.endswith("tokens.json")

    def test_path_contains_home_directory(self):
        """Token path should be relative to user's home directory."""
        result = get_default_token_path()
        home = str(Path.home())
        assert result.startswith(home)

    def test_path_structure(self):
        """Token path should have correct structure: ~/.config/whoop-scraper/tokens.json."""
        result = get_default_token_path()
        expected = str(Path.home() / ".config" / "whoop-scraper" / "tokens.json")
        assert result == expected


class TestGetSettings:
    """Test the get_settings function.

    This function returns a Settings instance. It's designed to be called
    when configuration is needed throughout the application.
    """

    def test_returns_settings_instance(self):
        """get_settings should return a Settings instance."""
        result = get_settings()
        assert isinstance(result, Settings)

    def test_can_be_called_multiple_times(self):
        """get_settings should work when called multiple times."""
        result1 = get_settings()
        result2 = get_settings()
        assert isinstance(result1, Settings)
        assert isinstance(result2, Settings)

    def test_returns_fresh_instance(self):
        """Each call to get_settings should return a new instance."""
        result1 = get_settings()
        result2 = get_settings()
        # They should be different objects (not a singleton)
        assert result1 is not result2

    def test_respects_environment_variables(self):
        """get_settings should load values from environment variables."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "get-settings-test-id"}):
            settings = get_settings()
            assert settings.client_id == "get-settings-test-id"


class TestSettingsModelConfig:
    """Test the Pydantic model configuration for Settings.

    These tests verify the model_config settings are properly applied,
    including the env_prefix and env_file options.
    """

    def test_env_prefix_is_whoop(self):
        """Settings should use WHOOP_ as environment variable prefix."""
        # This is implicitly tested by other tests, but we verify directly
        assert Settings.model_config.get("env_prefix") == "WHOOP_"

    def test_env_file_is_dotenv(self):
        """Settings should look for .env file by default."""
        assert Settings.model_config.get("env_file") == ".env"

    def test_env_file_encoding_is_utf8(self):
        """Settings should read .env file as UTF-8."""
        assert Settings.model_config.get("env_file_encoding") == "utf-8"
