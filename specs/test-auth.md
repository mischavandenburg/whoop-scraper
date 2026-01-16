# Specification: Auth Module Tests

## Target Module
`src/whoop_scraper/auth.py`

## Purpose
Test OAuth2 authentication, token management, and storage backends.

## What to Test

### 1. OAuthTokens Dataclass

#### is_expired Method
- Test returns True when expires_at is in the past
- Test returns True when expires_at is within 5 minute buffer
- Test returns False when expires_at is in the future (> 5 min)

#### to_dict Method
- Test returns dict with all fields
- Test expires_at is serialized as ISO string

#### from_dict Class Method
- Test creates OAuthTokens from dict
- Test parses expires_at from ISO string
- Test handles missing token_type (defaults to "bearer")

#### from_token_response Class Method
- Test creates tokens from API response format
- Test calculates expires_at from expires_in seconds
- Test handles default expires_in (3600)

### 2. TokenStorage (File-based)

#### save Method
- Test creates parent directories
- Test writes JSON to file
- Test sets file permissions to 0o600

#### load Method
- Test returns None when file doesn't exist
- Test loads tokens from file
- Test returns tokens from env vars when set (priority over file)
- Test handles corrupted JSON gracefully

#### clear Method
- Test deletes token file
- Test handles non-existent file gracefully

### 3. DatabaseTokenStorage

#### Encryption
- Test _encrypt returns encrypted string when key set
- Test _decrypt returns original string
- Test encryption is no-op when key is None

#### save Method
- Test upserts tokens to database
- Test encrypts tokens before saving

#### load Method
- Test loads from database first
- Test falls back to env vars when DB empty
- Test decrypts tokens after loading
- Test handles database errors gracefully

### 4. WhoopAuth

#### get_authorization_url Method
- Test returns valid URL with all required params
- Test includes all scopes
- Test state is random (different each call)

#### get_valid_token Method
- Test returns cached token if not expired
- Test loads from storage if no cached token
- Test refreshes if token is expired
- Test raises if no tokens available

## Test File Location
`tests/test_auth.py`

## Dependencies
- pytest
- pytest-mock
- freezegun (for time-based tests) - optional, can use mocker
- tmp_path fixture for file tests

## Time-Based Testing

For testing token expiry:

```python
from datetime import UTC, datetime, timedelta
from whoop_scraper.auth import OAuthTokens

def test_token_expired():
    """Test that expired tokens are detected."""
    tokens = OAuthTokens(
        access_token="test",
        refresh_token="test",
        expires_at=datetime.now(UTC) - timedelta(hours=1),
    )
    assert tokens.is_expired() is True

def test_token_expiring_soon():
    """Test that tokens expiring within 5 min buffer are considered expired."""
    tokens = OAuthTokens(
        access_token="test",
        refresh_token="test",
        expires_at=datetime.now(UTC) + timedelta(minutes=3),
    )
    assert tokens.is_expired() is True  # Within 5 min buffer

def test_token_valid():
    """Test that tokens with time remaining are valid."""
    tokens = OAuthTokens(
        access_token="test",
        refresh_token="test",
        expires_at=datetime.now(UTC) + timedelta(hours=1),
    )
    assert tokens.is_expired() is False
```

## File Storage Testing

```python
def test_token_storage_save(tmp_path):
    """Test saving tokens creates file with correct permissions."""
    token_file = tmp_path / "tokens.json"
    storage = TokenStorage(path=token_file)

    tokens = OAuthTokens(
        access_token="access",
        refresh_token="refresh",
        expires_at=datetime.now(UTC) + timedelta(hours=1),
    )

    storage.save(tokens)

    assert token_file.exists()
    assert (token_file.stat().st_mode & 0o777) == 0o600
```

## Priority
MEDIUM-HIGH - Auth is critical functionality but has more complexity than config.
