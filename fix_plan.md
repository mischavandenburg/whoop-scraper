# Fix Plan - Whoop Scraper Test Coverage

This file tracks the test implementation progress. Ralph updates this file after each loop.

## Current Status
- Test Coverage: ~15% (config module)
- Tests Written: 45
- Tests Passing: 45

## Priority Order

Tests are ordered by complexity (simplest first) to establish patterns before tackling harder modules.

### Phase 1: Foundation (HIGH PRIORITY)

- [x] **test_config.py** - Settings class, env vars, database_url property (COMPLETED)

### Phase 2: Core Logic (MEDIUM PRIORITY)

- [ ] **test_auth.py** - OAuthTokens dataclass, TokenStorage, token expiry
  - Time-based logic needs careful testing
  - File operations with tmp_path
  - See: specs/test-auth.md

- [ ] **test_api_client.py** - WhoopAPIClient, HTTP mocking, pagination
  - Requires httpx mocking patterns
  - Test pagination logic thoroughly
  - See: specs/test-api-client.md

### Phase 3: Integration (LOWER PRIORITY)

- [ ] **test_scraper.py** - WhoopScraper orchestration
  - Many dependencies to mock
  - Focus on error handling paths
  - See: specs/test-scraper.md

- [ ] **test_db_operations.py** - Database upsert operations
  - Mock psycopg cursor/connection
  - Verify SQL parameters
  - See: specs/test-db-operations.md

## Completed

- [x] **test_config.py** - 45 tests covering Settings defaults, env var loading, database_url property, get_default_token_path, get_settings, and model config validation. Uses `patch.dict(os.environ)` for isolation and `_env_file=None` to prevent .env file interference.

## Learnings

- Pydantic-settings will try to load from .env file by default. Use `Settings(_env_file=None)` in tests to prevent .env file interference and ensure reproducible tests.
- The `patch.dict(os.environ, {...})` context manager is the cleanest way to test environment variable loading.
- Settings model_config is accessible as a dict via `Settings.model_config.get("key")`.

## Blocked

<!-- Items that cannot be completed, with reasons -->
