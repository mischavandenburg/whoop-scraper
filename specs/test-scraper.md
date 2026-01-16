# Specification: Scraper Module Tests

## Target Module
`src/whoop_scraper/scraper.py`

## Purpose
Test the WhoopScraper orchestration class that coordinates API calls and database storage.

## What to Test

### 1. WhoopScraper Initialization

#### Date Range Handling
- Test default days=7 calculates correct date range
- Test explicit start_date/end_date overrides days parameter
- Test date range is stored correctly

#### Dependency Setup
- Test settings are loaded
- Test DatabaseTokenStorage is created with correct URL
- Test WhoopAuth is initialized with storage
- Test WhoopAPIClient is initialized with auth

### 2. scrape_all Method

#### Success Path
- Test calls all scrape methods in order
- Test returns stats dict with results
- Test database connection is established and closed

#### Error Handling
- Test continues scraping other endpoints if one fails
- Test captures errors in stats dict
- Test logs errors appropriately

### 3. Individual Scrape Methods

Each private scrape method should be tested:

#### _scrape_user_profile
- Test calls client.get_user_profile()
- Test calls ops.upsert_user_profile() with data
- Test records success in stats
- Test handles and logs errors

#### _scrape_body_measurement
- Test calls client.get_body_measurement()
- Test calls ops.upsert_body_measurement() with data
- Test records success in stats

#### _scrape_cycles
- Test calls client.get_cycles() with date range
- Test calls ops.upsert_cycles() with records
- Test records count in stats

#### _scrape_recovery
- Test calls client.get_recovery() with date range
- Test calls ops.upsert_recovery() with records

#### _scrape_sleep
- Test calls client.get_sleep() with date range
- Test calls ops.upsert_sleep() with records

#### _scrape_workouts
- Test calls client.get_workouts() with date range
- Test calls ops.upsert_workouts() with records

## Test File Location
`tests/test_scraper.py`

## Dependencies
- pytest
- pytest-mock
- Mock for psycopg.connect

## Mocking Strategy

The scraper has many dependencies that need mocking:

```python
import pytest
from unittest.mock import MagicMock, patch

@pytest.fixture
def mock_dependencies(mocker):
    """Mock all external dependencies for scraper tests."""
    # Mock settings
    mock_settings = mocker.Mock()
    mock_settings.database_url = "postgresql://test:test@localhost/test"
    mock_settings.encryption_key = None
    mocker.patch("whoop_scraper.scraper.get_settings", return_value=mock_settings)

    # Mock auth
    mock_auth = mocker.Mock()
    mocker.patch("whoop_scraper.scraper.WhoopAuth", return_value=mock_auth)

    # Mock API client
    mock_client = mocker.Mock()
    mocker.patch("whoop_scraper.scraper.WhoopAPIClient", return_value=mock_client)

    # Mock database connection
    mock_conn = MagicMock()
    mock_conn.__enter__ = MagicMock(return_value=mock_conn)
    mock_conn.__exit__ = MagicMock(return_value=False)
    mocker.patch("psycopg.connect", return_value=mock_conn)

    # Mock db operations
    mock_ops = mocker.patch("whoop_scraper.scraper.ops")

    return {
        "settings": mock_settings,
        "auth": mock_auth,
        "client": mock_client,
        "conn": mock_conn,
        "ops": mock_ops,
    }


def test_scrape_all_success(mock_dependencies):
    """Test successful scrape of all endpoints."""
    mock_client = mock_dependencies["client"]
    mock_ops = mock_dependencies["ops"]

    # Setup mock returns
    mock_client.get_user_profile.return_value = {"user_id": "123"}
    mock_client.get_body_measurement.return_value = {"weight_kilogram": 70}
    mock_client.get_cycles.return_value = [{"id": 1}]
    mock_client.get_recovery.return_value = [{"cycle_id": 1}]
    mock_client.get_sleep.return_value = [{"id": 1}]
    mock_client.get_workouts.return_value = [{"id": 1}]

    mock_ops.upsert_cycles.return_value = 1
    mock_ops.upsert_recovery.return_value = 1
    mock_ops.upsert_sleep.return_value = 1
    mock_ops.upsert_workouts.return_value = 1

    scraper = WhoopScraper(days=7)
    stats = scraper.scrape_all()

    assert stats["user_profile"]["success"] is True
    assert stats["cycles"]["records"] == 1
```

## Priority
LOW - This module orchestrates other modules, so test those first.
