# Specification: API Client Module Tests

## Target Module
`src/whoop_scraper/api_client.py`

## Purpose
Test the WhoopAPIClient class and helper functions for interacting with the Whoop API.

## What to Test

### 1. get_date_range Function
- Test it returns tuple of (start_date, end_date)
- Test format is YYYY-MM-DD (ISO format)
- Test that date math is correct (end_date - days = start_date)
- Test with various day values (1, 7, 30)

### 2. WhoopAPIClient Initialization
- Test client stores auth reference correctly
- Test client can be instantiated with mock auth

### 3. _get_headers Method
- Test it returns dict with Authorization header
- Test Bearer token format is correct
- Test Content-Type header is application/json

### 4. _get Method (Private, but important)
- Test it constructs correct URL with BASE_URL
- Test it passes headers from _get_headers
- Test it passes query params correctly
- Test it calls raise_for_status
- Test it returns parsed JSON

### 5. _get_paginated Method
- Test it handles single page response (no next_token)
- Test it handles multi-page response (follows next_token)
- Test date formatting in params (ISO with timezone)
- Test it accumulates records from all pages

### 6. API Endpoint Methods
Each should be tested for correct endpoint and parameter passing:
- `get_user_profile()` - calls /user/profile/basic
- `get_body_measurement()` - calls /user/measurement/body
- `get_cycles(start, end)` - calls /cycle with pagination
- `get_recovery(start, end)` - calls /recovery with pagination
- `get_sleep(start, end)` - calls /activity/sleep with pagination
- `get_workouts(start, end)` - calls /activity/workout with pagination

## Test File Location
`tests/test_api_client.py`

## Dependencies
- pytest
- pytest-mock
- httpx (for MockTransport or direct mocking)

## Mocking Strategy

Mock httpx.get to avoid real API calls:

```python
def test_get_user_profile(mocker):
    """Test fetching user profile calls correct endpoint."""
    mock_auth = mocker.Mock()
    mock_auth.get_valid_token.return_value = "test-token"

    mock_response = mocker.Mock()
    mock_response.json.return_value = {"user_id": "123", "email": "test@example.com"}
    mock_response.raise_for_status = mocker.Mock()

    mocker.patch("httpx.get", return_value=mock_response)

    client = WhoopAPIClient(mock_auth)
    result = client.get_user_profile()

    assert result["user_id"] == "123"
    httpx.get.assert_called_once()
    call_args = httpx.get.call_args
    assert "/user/profile/basic" in call_args[0][0]
```

## Pagination Test Example

```python
def test_pagination_follows_next_token(mocker):
    """Test that paginated endpoints follow next_token until exhausted."""
    mock_auth = mocker.Mock()
    mock_auth.get_valid_token.return_value = "test-token"

    # First page has next_token, second page doesn't
    responses = [
        {"records": [{"id": 1}], "next_token": "page2"},
        {"records": [{"id": 2}], "next_token": None},
    ]
    mock_response = mocker.Mock()
    mock_response.json.side_effect = responses
    mock_response.raise_for_status = mocker.Mock()

    mocker.patch("httpx.get", return_value=mock_response)

    client = WhoopAPIClient(mock_auth)
    result = client.get_cycles("2024-01-01", "2024-01-07")

    assert len(result) == 2
    assert httpx.get.call_count == 2
```

## Priority
MEDIUM - Depends on understanding the mocking patterns established in test-config.
