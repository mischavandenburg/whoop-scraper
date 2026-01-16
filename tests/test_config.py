"""Tests for the config module.

These tests verify that the Settings class correctly loads configuration
from environment variables with the WHOOP_ prefix, provides sensible defaults,
and constructs valid database URLs. This module is tested first as it has
no external dependencies and establishes foundational testing patterns.

Test Coverage:
- Settings class default values
- Environment variable loading with WHOOP_ prefix
- Integer parsing for db_port and scrape_days
- database_url property construction
- get_default_token_path function
- get_settings function
"""
import os
from pathlib import Path
from unittest.mock import patch

import pytest

from whoop_scraper.config import Settings, get_default_token_path, get_settings


class TestSettingsDefaults:
    """Test default values when no environment variables are set.

    These tests verify that the Settings class provides sensible defaults
    for local development when environment variables are not configured.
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
        """Default scrape_days should be 7 for weekly scraping."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.scrape_days == 7

    def test_default_client_id(self):
        """Default client_id should be empty string (must be configured)."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.client_id == ""

    def test_default_client_secret(self):
        """Default client_secret should be empty string (must be configured)."""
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
        """Default token_path should be empty string (uses get_default_token_path)."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.token_path == ""

    def test_default_encryption_key(self):
        """Default encryption_key should be empty string."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.encryption_key == ""


class TestEnvironmentVariableLoading:
    """Test that environment variables with WHOOP_ prefix are loaded correctly.

    These tests verify that the Settings class respects the WHOOP_ prefix
    and correctly parses string and integer values from environment variables.
    """

    def test_client_id_from_env(self):
        """WHOOP_CLIENT_ID should populate client_id setting."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "test-client-id"}, clear=True):
            settings = Settings()
            assert settings.client_id == "test-client-id"

    def test_client_secret_from_env(self):
        """WHOOP_CLIENT_SECRET should populate client_secret setting."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_SECRET": "super-secret"}, clear=True):
            settings = Settings()
            assert settings.client_secret == "super-secret"

    def test_db_host_from_env(self):
        """WHOOP_DB_HOST should populate db_host setting."""
        with patch.dict(os.environ, {"WHOOP_DB_HOST": "db.example.com"}, clear=True):
            settings = Settings()
            assert settings.db_host == "db.example.com"

    def test_db_port_from_env(self):
        """WHOOP_DB_PORT should populate db_port as integer."""
        with patch.dict(os.environ, {"WHOOP_DB_PORT": "5433"}, clear=True):
            settings = Settings()
            assert settings.db_port == 5433
            assert isinstance(settings.db_port, int)

    def test_db_name_from_env(self):
        """WHOOP_DB_NAME should populate db_name setting."""
        with patch.dict(os.environ, {"WHOOP_DB_NAME": "whoop_data"}, clear=True):
            settings = Settings()
            assert settings.db_name == "whoop_data"

    def test_db_user_from_env(self):
        """WHOOP_DB_USER should populate db_user setting."""
        with patch.dict(os.environ, {"WHOOP_DB_USER": "admin"}, clear=True):
            settings = Settings()
            assert settings.db_user == "admin"

    def test_db_password_from_env(self):
        """WHOOP_DB_PASSWORD should populate db_password setting."""
        with patch.dict(os.environ, {"WHOOP_DB_PASSWORD": "secret123"}, clear=True):
            settings = Settings()
            assert settings.db_password == "secret123"

    def test_scrape_days_from_env(self):
        """WHOOP_SCRAPE_DAYS should populate scrape_days as integer."""
        with patch.dict(os.environ, {"WHOOP_SCRAPE_DAYS": "30"}, clear=True):
            settings = Settings()
            assert settings.scrape_days == 30
            assert isinstance(settings.scrape_days, int)

    def test_access_token_from_env(self):
        """WHOOP_ACCESS_TOKEN should populate access_token setting."""
        with patch.dict(os.environ, {"WHOOP_ACCESS_TOKEN": "access-123"}, clear=True):
            settings = Settings()
            assert settings.access_token == "access-123"

    def test_refresh_token_from_env(self):
        """WHOOP_REFRESH_TOKEN should populate refresh_token setting."""
        with patch.dict(os.environ, {"WHOOP_REFRESH_TOKEN": "refresh-456"}, clear=True):
            settings = Settings()
            assert settings.refresh_token == "refresh-456"

    def test_token_path_from_env(self):
        """WHOOP_TOKEN_PATH should populate token_path setting."""
        with patch.dict(os.environ, {"WHOOP_TOKEN_PATH": "/custom/tokens.json"}, clear=True):
            settings = Settings()
            assert settings.token_path == "/custom/tokens.json"

    def test_encryption_key_from_env(self):
        """WHOOP_ENCRYPTION_KEY should populate encryption_key setting."""
        with patch.dict(os.environ, {"WHOOP_ENCRYPTION_KEY": "fernet-key-here"}, clear=True):
            settings = Settings()
            assert settings.encryption_key == "fernet-key-here"

    def test_multiple_env_vars(self):
        """Multiple environment variables should be loaded together."""
        env_vars = {
            "WHOOP_CLIENT_ID": "my-client",
            "WHOOP_CLIENT_SECRET": "my-secret",
            "WHOOP_DB_HOST": "postgres.local",
            "WHOOP_DB_PORT": "5434",
            "WHOOP_SCRAPE_DAYS": "14",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            assert settings.client_id == "my-client"
            assert settings.client_secret == "my-secret"
            assert settings.db_host == "postgres.local"
            assert settings.db_port == 5434
            assert settings.scrape_days == 14

    def test_env_var_without_prefix_ignored(self):
        """Environment variables without WHOOP_ prefix should be ignored."""
        with patch.dict(os.environ, {"CLIENT_ID": "wrong-prefix"}, clear=True):
            settings = Settings()
            assert settings.client_id == ""  # Should use default, not the unprefixed var


class TestDatabaseUrl:
    """Test the database_url property construction.

    These tests verify that the database_url property correctly constructs
    a PostgreSQL connection URL from individual settings.
    """

    def test_database_url_with_defaults(self):
        """database_url should construct URL from default settings."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            expected = "postgresql://health:@localhost:5432/health"
            assert settings.database_url == expected

    def test_database_url_with_custom_settings(self):
        """database_url should use custom settings when provided."""
        env_vars = {
            "WHOOP_DB_USER": "admin",
            "WHOOP_DB_PASSWORD": "mypassword",
            "WHOOP_DB_HOST": "db.example.com",
            "WHOOP_DB_PORT": "5433",
            "WHOOP_DB_NAME": "whoop_db",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            expected = "postgresql://admin:mypassword@db.example.com:5433/whoop_db"
            assert settings.database_url == expected

    def test_database_url_with_special_chars_in_password(self):
        """database_url should handle special characters in password."""
        env_vars = {
            "WHOOP_DB_USER": "user",
            "WHOOP_DB_PASSWORD": "p@ss:word/123",
            "WHOOP_DB_HOST": "localhost",
            "WHOOP_DB_PORT": "5432",
            "WHOOP_DB_NAME": "test",
        }
        with patch.dict(os.environ, env_vars, clear=True):
            settings = Settings()
            # Note: This tests current behavior - special chars are included as-is
            expected = "postgresql://user:p@ss:word/123@localhost:5432/test"
            assert settings.database_url == expected

    def test_database_url_is_property(self):
        """database_url should be a property, not a stored value."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            # Verify it's computed dynamically by checking type
            assert isinstance(type(settings).database_url, property)

    def test_database_url_format(self):
        """database_url should follow postgresql:// URL format."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.database_url.startswith("postgresql://")
            assert "@" in settings.database_url
            assert ":" in settings.database_url


class TestGetDefaultTokenPath:
    """Test the get_default_token_path function.

    These tests verify that get_default_token_path returns a path
    in the user's config directory.
    """

    def test_returns_string(self):
        """get_default_token_path should return a string."""
        result = get_default_token_path()
        assert isinstance(result, str)

    def test_path_in_config_directory(self):
        """Path should be in ~/.config/whoop-scraper/ directory."""
        result = get_default_token_path()
        assert ".config/whoop-scraper" in result

    def test_path_ends_with_tokens_json(self):
        """Path should end with tokens.json filename."""
        result = get_default_token_path()
        assert result.endswith("tokens.json")

    def test_path_is_absolute(self):
        """Path should be an absolute path."""
        result = get_default_token_path()
        assert Path(result).is_absolute()

    def test_path_uses_home_directory(self):
        """Path should be based on user's home directory."""
        result = get_default_token_path()
        home = str(Path.home())
        assert result.startswith(home)


class TestGetSettings:
    """Test the get_settings function.

    These tests verify that get_settings returns a valid Settings instance.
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

    def test_respects_environment_variables(self):
        """get_settings should respect environment variables."""
        with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "test-id"}, clear=True):
            settings = get_settings()
            assert settings.client_id == "test-id"

    def test_returns_new_instance_each_call(self):
        """get_settings creates a new instance each call (not a true singleton)."""
        with patch.dict(os.environ, {}, clear=True):
            result1 = get_settings()
            result2 = get_settings()
            # They are different instances (not the same object)
            assert result1 is not result2


class TestSettingsModelConfig:
    """Test the Settings model configuration.

    These tests verify the Pydantic settings configuration.
    """

    def test_env_prefix_is_whoop(self):
        """Settings should use WHOOP_ as environment variable prefix."""
        assert Settings.model_config.get("env_prefix") == "WHOOP_"

    def test_env_file_is_dotenv(self):
        """Settings should load from .env file."""
        assert Settings.model_config.get("env_file") == ".env"

    def test_env_file_encoding_is_utf8(self):
        """Settings should use UTF-8 encoding for .env file."""
        assert Settings.model_config.get("env_file_encoding") == "utf-8"
