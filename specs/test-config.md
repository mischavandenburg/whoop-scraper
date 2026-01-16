# Specification: Config Module Tests

## Target Module
`src/whoop_scraper/config.py`

## Purpose
Test the Settings class and configuration loading from environment variables.

## What to Test

### 1. Settings Defaults
- Test that Settings class has correct default values when no env vars set
- Default `db_host` should be "localhost"
- Default `db_port` should be 5432
- Default `db_name` should be "health"
- Default `scrape_days` should be 7

### 2. Environment Variable Loading
- Test that WHOOP_ prefix is respected
- Test that `WHOOP_CLIENT_ID` populates `client_id`
- Test that `WHOOP_DB_HOST` populates `db_host`
- Test integer parsing (db_port, scrape_days)

### 3. database_url Property
- Test that `database_url` constructs correct PostgreSQL URL
- Format: `postgresql://{user}:{password}@{host}:{port}/{name}`
- Test with various combinations of settings

### 4. get_default_token_path Function
- Test it returns path in ~/.config/whoop-scraper/
- Test return value is a string

### 5. get_settings Function
- Test it returns a Settings instance
- Test it can be called multiple times

## Test File Location
`tests/test_config.py`

## Dependencies
- pytest
- pytest-mock (for mocking os.environ)
- No external services needed

## Example Test Structure

```python
"""Tests for config module.

These tests verify that the Settings class correctly loads configuration
from environment variables with the WHOOP_ prefix, provides sensible defaults,
and constructs valid database URLs.
"""
import os
from unittest.mock import patch

import pytest

from whoop_scraper.config import Settings, get_default_token_path, get_settings


class TestSettingsDefaults:
    """Test default values when no environment variables are set."""

    def test_default_db_host(self):
        """Default database host should be localhost for local development."""
        with patch.dict(os.environ, {}, clear=True):
            settings = Settings()
            assert settings.db_host == "localhost"

    # ... more tests
```

## Priority
HIGH - This is the simplest module, test it first to validate the testing setup works.
