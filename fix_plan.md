# Fix Plan - Whoop Scraper Test Coverage

This file tracks the test implementation progress. Ralph updates this file after each loop.

## Current Status
- Test Coverage: ~20% (config module)
- Tests Written: 43
- Tests Passing: 43

## Priority Order

Tests are ordered by complexity (simplest first) to establish patterns before tackling harder modules.

### Phase 1: Foundation (HIGH PRIORITY)

- [x] **test_config.py** - Settings class, env vars, database_url property
  - COMPLETED: 43 tests covering all Settings defaults, env var loading, database_url property, get_default_token_path, and get_settings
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

- [x] **test_config.py** (43 tests) - Completed in iteration 1
  - Tests Settings defaults, env var loading with WHOOP_ prefix, integer parsing
  - Tests database_url property construction
  - Tests get_default_token_path and get_settings functions
  - Tests model configuration (env_prefix, env_file, encoding)

## Learnings

- Use `patch.dict(os.environ, {...}, clear=True)` to isolate tests from actual environment variables
- pydantic-settings Settings class stores model_config as a dict, accessible via `.model_config.get()`
- Tests run fast (43 tests in 0.16s) when no external I/O is involved

## Blocked

<!-- Items that cannot be completed, with reasons -->
