# Fix Plan - Whoop Scraper Test Coverage

This file tracks the test implementation progress. Ralph updates this file after each loop.

## Current Status
- Test Coverage: ~15% (config module)
- Tests Written: 42
- Tests Passing: 42

## Priority Order

Tests are ordered by complexity (simplest first) to establish patterns before tackling harder modules.

### Phase 1: Foundation (HIGH PRIORITY)

- [x] **test_config.py** - Settings class, env vars, database_url property
  - COMPLETED: 42 tests covering all settings, env loading, database_url, helpers
  - See: specs/test-config.md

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

- [x] **test_config.py** (2026-01-16)
  - 42 tests for Settings class
  - Covers: defaults, env var loading, integer parsing, database_url property
  - Covers: get_default_token_path, get_settings functions
  - Covers: model_config validation
  - Pattern: use patch.dict(os.environ, {...}, clear=True) for env isolation

## Learnings

- pydantic-settings reads from .env file automatically; use `clear=True` in patch.dict to fully isolate tests
- Settings creates new instances each call (not singleton) - important for understanding caching behavior
- model_config dict can be directly accessed on the class for testing configuration

## Blocked

<!-- Items that cannot be completed, with reasons -->
