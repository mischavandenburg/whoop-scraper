# Specification: Database Operations Module Tests

## Target Module
`src/whoop_scraper/db/operations.py`

## Purpose
Test database upsert operations for all Whoop data types.

## What to Test

### 1. upsert_user_profile
- Test inserts new user profile
- Test updates existing user profile (upsert)
- Test handles missing fields with defaults
- Test commits transaction

### 2. upsert_body_measurement
- Test deletes old measurement before insert
- Test inserts new measurement
- Test handles missing user_id with default

### 3. upsert_cycles
- Test returns 0 for empty records list
- Test inserts multiple cycle records
- Test upserts existing cycles (ON CONFLICT)
- Test extracts score fields correctly
- Test handles None score dict

### 4. upsert_recovery
- Test returns 0 for empty records list
- Test inserts recovery records
- Test extracts nested score fields
- Test handles None values in score

### 5. upsert_sleep
- Test returns 0 for empty records list
- Test inserts sleep records
- Test extracts stage_summary fields
- Test extracts sleep_needed fields
- Test handles nap boolean

### 6. upsert_workouts
- Test returns 0 for empty records list
- Test inserts workout records
- Test extracts zone_duration fields
- Test handles missing optional fields

## Test File Location
`tests/test_db_operations.py`

## Dependencies
- pytest
- pytest-mock
- psycopg mocking OR testcontainers for real DB

## Testing Strategy Options

### Option A: Mock psycopg (Simpler, faster)

```python
from unittest.mock import MagicMock

def test_upsert_user_profile(mocker):
    """Test user profile upsert executes correct SQL."""
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conn.cursor.return_value.__enter__ = MagicMock(return_value=mock_cursor)
    mock_conn.cursor.return_value.__exit__ = MagicMock(return_value=False)

    data = {
        "user_id": "123",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
    }

    upsert_user_profile(mock_conn, data)

    mock_cursor.execute.assert_called_once()
    call_args = mock_cursor.execute.call_args
    assert "INSERT INTO whoop_user_profile" in call_args[0][0]
    assert call_args[0][1]["user_id"] == "123"
    mock_conn.commit.assert_called_once()
```

### Option B: Use SQLite in-memory (Middle ground)

Not recommended - SQL syntax differs from PostgreSQL.

### Option C: Use testcontainers (Most realistic)

```python
import pytest
from testcontainers.postgres import PostgresContainer

@pytest.fixture(scope="module")
def postgres_container():
    """Start PostgreSQL container for integration tests."""
    with PostgresContainer("postgres:15") as postgres:
        yield postgres

@pytest.fixture
def db_connection(postgres_container):
    """Get database connection and initialize schema."""
    import psycopg
    conn = psycopg.connect(postgres_container.get_connection_url())
    # Initialize schema here
    yield conn
    conn.close()
```

## Recommended Approach

Use **Option A (mocking)** for unit tests - faster, no external dependencies.
Consider Option C for integration tests if time permits.

## Sample Test Data

```python
SAMPLE_CYCLE = {
    "id": 12345,
    "user_id": "user-123",
    "start": "2024-01-15T00:00:00.000Z",
    "end": "2024-01-15T23:59:59.999Z",
    "timezone_offset": "-08:00",
    "score": {
        "strain": 12.5,
        "kilojoule": 2500,
        "average_heart_rate": 65,
        "max_heart_rate": 180,
    },
}

SAMPLE_RECOVERY = {
    "cycle_id": 12345,
    "user_id": "user-123",
    "sleep_id": 67890,
    "score": {
        "recovery_score": 85,
        "resting_heart_rate": 52,
        "hrv_rmssd_milli": 45.5,
        "spo2_percentage": 98.5,
        "skin_temp_celsius": 36.5,
    },
}

SAMPLE_SLEEP = {
    "id": 67890,
    "user_id": "user-123",
    "start": "2024-01-15T22:00:00.000Z",
    "end": "2024-01-16T06:30:00.000Z",
    "timezone_offset": "-08:00",
    "nap": False,
    "score": {
        "stage_summary": {
            "total_in_bed_time_milli": 30600000,
            "total_awake_time_milli": 1800000,
            "total_light_sleep_time_milli": 14400000,
            "total_slow_wave_sleep_time_milli": 7200000,
            "total_rem_sleep_time_milli": 5400000,
        },
        "sleep_needed": {
            "baseline_milli": 28800000,
            "need_from_sleep_debt_milli": 0,
        },
        "respiratory_rate": 14.5,
        "sleep_performance_percentage": 95,
    },
}

SAMPLE_WORKOUT = {
    "id": 11111,
    "user_id": "user-123",
    "start": "2024-01-15T07:00:00.000Z",
    "end": "2024-01-15T08:00:00.000Z",
    "sport_id": 1,
    "score": {
        "strain": 15.2,
        "average_heart_rate": 145,
        "max_heart_rate": 175,
        "kilojoule": 800,
        "zone_duration": {
            "zone_zero_milli": 60000,
            "zone_one_milli": 300000,
            "zone_two_milli": 900000,
            "zone_three_milli": 1200000,
            "zone_four_milli": 600000,
            "zone_five_milli": 540000,
        },
    },
}
```

## Priority
LOW - Database operations are straightforward upserts. Test after core logic.
