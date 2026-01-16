# Fix Plan - Whoop Scraper Test Coverage

This file tracks the test implementation progress. Ralph updates this file after each loop.

## Current Status
- Test Coverage: 0%
- Tests Written: 0
- Tests Passing: 0

## Priority Order

Tests are ordered by complexity (simplest first) to establish patterns before tackling harder modules.

### Phase 1: Foundation (HIGH PRIORITY)

- [ ] **test_config.py** - Settings class, env vars, database_url property
  - Simplest module, establishes testing patterns
  - No external dependencies to mock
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

<!-- Ralph moves completed items here -->

## Learnings

<!-- Ralph adds learnings discovered during implementation -->

## Blocked

<!-- Items that cannot be completed, with reasons -->
