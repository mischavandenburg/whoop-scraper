"""Tests for the config module.

This module tests the Settings class, environment variable loading,
database URL construction, and helper functions. The Settings class is
central to the application's configuration management and uses pydantic-settings
to load configuration from environment variables with the WHOOP_ prefix.

Testing configuration is important because:
- Environment variable parsing must handle type coercion correctly
- Database URLs must be constructed properly for PostgreSQL connections
- Default values must work for local development without explicit config
"""

import os
from pathlib import Path
from unittest.mock import patch

import pytest

from whoop_scraper.config import Settings, get_default_token_path, get_settings


class TestSettingsDefaults:
    """Test default values when no environment variables are set.

    These tests verify that the Settings class provides sensible defaults
    for local development, allowing the application to run without explicit
    configuration in a development environment.
    """

    def test_default_db_host(self):
        """Default database host should be localhost for local development."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_host == "localhost"

    def test_default_db_port(self):
        """Default database port should be 5432 (standard PostgreSQL port)."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_port == 5432

    def test_default_db_name(self):
        """Default database name should be 'health'."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_name == "health"

    def test_default_db_user(self):
        """Default database user should be 'health'."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_user == "health"

    def test_default_db_password(self):
        """Default database password should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_password == ""

    def test_default_scrape_days(self):
        """Default scrape_days should be 7 (one week of data)."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.scrape_days == 7

    def test_default_client_id(self):
        """Default client_id should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.client_id == ""

    def test_default_client_secret(self):
        """Default client_secret should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.client_secret == ""

    def test_default_access_token(self):
        """Default access_token should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.access_token == ""

    def test_default_refresh_token(self):
        """Default refresh_token should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.refresh_token == ""

    def test_default_token_path(self):
        """Default token_path should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.token_path == ""

    def test_default_encryption_key(self):
        """Default encryption_key should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.encryption_key == ""


class TestEnvironmentVariableLoading:
    """Test that environment variables are correctly loaded with WHOOP_ prefix.

    The Settings class uses pydantic-settings with env_prefix="WHOOP_",
    meaning all environment variables must be prefixed with WHOOP_.
    These tests verify the prefix is respected and values are correctly parsed.
    """

    def test_client_id_from_env(self):
        """WHOOP_CLIENT_ID should populate client_id field."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "test-client-123"}, clear=True):
            settings = Settings()
            assert settings.client_id == "test-client-123"

    def test_client_secret_from_env(self):
        """WHOOP_CLIENT_SECRET should populate client_secret field."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_SECRET": "secret-456"}, clear=True):
            settings = Settings()
            assert settings.client_secret == "secret-456"

    def test_db_host_from_env(self):
        """WHOOP_DB_HOST should override default db_host."""
        with patch.dict(os.environ, {"WHOOP_DB_HOST": "db.example.com"}, clear=True):
            settings = Settings()
            assert settings.db_host == "db.example.com"

    def test_db_port_integer_parsing(self):
        """WHOOP_DB_PORT should be parsed as integer."""
        with patch.dict(os.environ, {"WHOOP_DB_PORT": "5433"}, clear=True):
            settings = Settings()
            assert settings.db_port == 5433
            assert isinstance(settings.db_port, int)

    def test_db_name_from_env(self):
        """WHOOP_DB_NAME should override default db_name."""
        with patch.dict(os.environ, {"WHOOP_DB_NAME": "production_db"}, clear=True):
            settings = Settings()
            assert settings.db_name == "production_db"

    def test_db_user_from_env(self):
        """WHOOP_DB_USER should override default db_user."""
        with patch.dict(os.environ, {"WHOOP_DB_USER": "admin"}, clear=True):
            settings = Settings()
            assert settings.db_user == "admin"

    def test_db_password_from_env(self):
        """WHOOP_DB_PASSWORD should populate db_password field."""
        with patch.dict(os.environ, {"WHOOP_DB_PASSWORD": "supersecret"}, clear=True):
            settings = Settings()
            assert settings.db_password == "supersecret"

    def test_scrape_days_integer_parsing(self):
        """WHOOP_SCRAPE_DAYS should be parsed as integer."""
        with patch.dict(os.environ, {"WHOOP_SCRAPE_DAYS": "30"}, clear=True):
            settings = Settings()
            assert settings.scrape_days == 30
            assert isinstance(settings.scrape_days, int)

    def test_access_token_from_env(self):
        """WHOOP_ACCESS_TOKEN should populate access_token for containerized deployments."""
        with patch.dict(os.environ, {"WHOOP_ACCESS_TOKEN": "token123"}, clear=True):
            settings = Settings()
            assert settings.access_token == "token123"

    def test_refresh_token_from_env(self):
        """WHOOP_REFRESH_TOKEN should populate refresh_token for containerized deployments."""
        with patch.dict(os.environ, {"WHOOP_REFRESH_TOKEN": "refresh456"}, clear=True):
            settings = Settings()
            assert settings.refresh_token == "refresh456"

    def test_token_path_from_env(self):
        """WHOOP_TOKEN_PATH should populate token_path field."""
        with patch.dict(os.environ, {"WHOOP_TOKEN_PATH": "/custom/tokens.json"}, clear=True):
            settings = Settings()
            assert settings.token_path == "/custom/tokens.json"

    def test_encryption_key_from_env(self):
        """WHOOP_ENCRYPTION_KEY should populate encryption_key field."""
        with patch.dict(os.environ, {"WHOOP_ENCRYPTION_KEY": "fernet-key-here"}, clear=True):
            settings = Settings()
            assert settings.encryption_key == "fernet-key-here"

    def test_multiple_env_vars(self):
        """Multiple environment variables should all be loaded correctly."""
        env_vars = {
            "WHOOP_CLIENT_ID": "multi-client",
            "WHOOP_CLIENT_SECRET": "multi-secret",
            "WHOOP_DB_HOST": "multi.db.com",
            "WHOOP_DB_PORT": "5434",
            "WHOOP_SCRAPE_DAYS": "14",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            assert settings.client_id == "multi-client"
            assert settings.client_secret == "multi-secret"
            assert settings.db_host == "multi.db.com"
            assert settings.db_port == 5434
            assert settings.scrape_days == 14

    def test_env_var_without_prefix_ignored(self):
        """Environment variables without WHOOP_ prefix should be ignored."""
        with patch.dict(os.environ, {"CLIENT_ID": "no-prefix"}, clear=True):
            settings = Settings()
            # Should use default empty string, not the unprefixed env var
            assert settings.client_id == ""


class TestDatabaseUrl:
    """Test the database_url property construction.

    The database_url property constructs a PostgreSQL connection URL
    from individual settings. This is used by database clients to
    establish connections to the PostgreSQL database.
    """

    def test_database_url_with_defaults(self):
        """database_url should use default values when no env vars set."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.database_url == "postgresql://health:@localhost:5432/health"

    def test_database_url_format(self):
        """database_url should follow postgresql://user:password@host:port/dbname format."""
        env_vars = {
            "WHOOP_DB_USER": "testuser",
            "WHOOP_DB_PASSWORD": "testpass",
            "WHOOP_DB_HOST": "testhost",
            "WHOOP_DB_PORT": "5555",
            "WHOOP_DB_NAME": "testdb",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            assert settings.database_url == "postgresql://testuser:testpass@testhost:5555/testdb"

    def test_database_url_with_empty_password(self):
        """database_url should handle empty password correctly."""
        env_vars = {
            "WHOOP_DB_USER": "admin",
            "WHOOP_DB_PASSWORD": "",
            "WHOOP_DB_HOST": "localhost",
            "WHOOP_DB_PORT": "5432",
            "WHOOP_DB_NAME": "mydb",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            assert settings.database_url == "postgresql://admin:@localhost:5432/mydb"

    def test_database_url_with_special_characters_in_password(self):
        """database_url should include special characters in password as-is.

        Note: URL encoding of special characters is the responsibility of
        the database client, not the configuration module.
        """
        env_vars = {
            "WHOOP_DB_USER": "user",
            "WHOOP_DB_PASSWORD": "p@ss!word#123",
            "WHOOP_DB_HOST": "localhost",
            "WHOOP_DB_PORT": "5432",
            "WHOOP_DB_NAME": "db",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            assert settings.database_url == "postgresql://user:p@ss!word#123@localhost:5432/db"


class TestGetDefaultTokenPath:
    """Test the get_default_token_path helper function.

    This function provides the default location for storing OAuth tokens
    in the user's home directory under .config/whoop-scraper/.
    """

    def test_returns_string(self):
        """get_default_token_path should return a string."""
        result = get_default_token_path()
        assert isinstance(result, str)

    def test_path_in_config_directory(self):
        """Token path should be in ~/.config/whoop-scraper/ directory."""
        result = get_default_token_path()
        assert ".config/whoop-scraper" in result

    def test_path_ends_with_tokens_json(self):
        """Token path should end with tokens.json filename."""
        result = get_default_token_path()
        assert result.endswith("tokens.json")

    def test_path_starts_with_home(self):
        """Token path should start with user's home directory."""
        result = get_default_token_path()
        home = str(Path.home())
        assert result.startswith(home)

    def test_path_is_absolute(self):
        """Token path should be an absolute path."""
        result = get_default_token_path()
        assert Path(result).is_absolute()


class TestGetSettings:
    """Test the get_settings helper function.

    This function provides a convenient way to get a Settings instance.
    It creates a new instance each time (not a true singleton).
    """

    def test_returns_settings_instance(self):
        """get_settings should return a Settings instance."""
        with patch.dict(os.environ, {}, clear=True):
            result = get_settings()
            assert isinstance(result, Settings)

    def test_can_be_called_multiple_times(self):
        """get_settings should work when called multiple times."""
        with patch.dict(os.environ, {}, clear=True):
            result1 = get_settings()
            result2 = get_settings()
            assert isinstance(result1, Settings)
            assert isinstance(result2, Settings)

    def test_returns_new_instance_each_call(self):
        """get_settings creates new instances, not singletons.

        This is important to understand because settings are not cached -
        each call creates a fresh instance from current environment.
        """
        with patch.dict(os.environ, {}, clear=True):
            result1 = get_settings()
            result2 = get_settings()
            # Should be equal in values but different objects
            assert result1 is not result2

    def test_reflects_current_environment(self):
        """get_settings should reflect current environment variables."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "env-client"}, clear=True):
            result = get_settings()
            assert result.client_id == "env-client"


class TestSettingsModelConfig:
    """Test the model_config settings of the Settings class.

    The Settings class uses pydantic-settings SettingsConfigDict to configure
    how settings are loaded from environment variables and .env files.
    """

    def test_env_prefix_is_whoop(self):
        """Settings should use WHOOP_ as environment variable prefix."""
        assert Settings.model_config["env_prefix"] == "WHOOP_"

    def test_env_file_is_dotenv(self):
        """Settings should read from .env file."""
        assert Settings.model_config["env_file"] == ".env"

    def test_env_file_encoding_is_utf8(self):
        """Settings should use UTF-8 encoding for .env file."""
        assert Settings.model_config["env_file_encoding"] == "utf-8"
