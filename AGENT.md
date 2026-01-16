# AGENT.md - Whoop Scraper Development Guide

This file contains instructions for building, testing, and working with the whoop-scraper codebase.
Ralph updates this file when learning new things about the project.

## Project Structure

```
whoop-scraper/
├── src/whoop_scraper/
│   ├── __init__.py      # CLI entry point
│   ├── config.py        # Pydantic settings (env vars)
│   ├── api_client.py    # Whoop API client (httpx)
│   ├── auth.py          # OAuth2 authentication
│   ├── scraper.py       # Main orchestration
│   └── db/
│       ├── operations.py # Database upsert operations
│       └── schema.py     # SQL schema definitions
├── tests/               # Test files go here
├── specs/               # Test specifications
├── PROMPT.md            # Ralph loop prompt
├── fix_plan.md          # Current todo list
└── pyproject.toml       # Project dependencies
```

## Environment Setup

```bash
# Install dependencies
uv sync

# Install with dev dependencies
uv sync --all-extras
```

## Running Tests

```bash
# Run all tests
uv run pytest -v

# Run specific test file
uv run pytest tests/test_config.py -v

# Run with coverage
uv run pytest --cov=whoop_scraper --cov-report=term-missing

# Run single test
uv run pytest tests/test_config.py::test_settings_defaults -v
```

## Linting and Type Checking

```bash
# Linting
uv run ruff check .

# Type checking
uv run mypy src/
```

## Test Patterns

### Mocking httpx (for API tests)

```python
import httpx
from pytest_mock import MockerFixture

def test_api_call(mocker: MockerFixture):
    mock_response = mocker.Mock()
    mock_response.json.return_value = {"data": "test"}
    mock_response.raise_for_status = mocker.Mock()

    mocker.patch.object(httpx, "get", return_value=mock_response)
    # ... test code
```

### Mocking environment variables

```python
import os
from unittest.mock import patch

def test_with_env_vars():
    with patch.dict(os.environ, {"WHOOP_CLIENT_ID": "test-id"}):
        # ... test code
```

### Testing with temporary files

```python
import tempfile
from pathlib import Path

def test_file_storage(tmp_path: Path):
    token_file = tmp_path / "tokens.json"
    # ... test code
```

## Git Workflow

After making changes:
```bash
git add -A
git commit -m "descriptive message"
git push origin ralph
```

## Learnings

<!-- Ralph adds learnings here -->

- pytest-mock provides the `mocker` fixture for easy mocking
- Use `tmp_path` fixture for temporary file tests
- httpx.MockTransport can be used for more complex API mocking
- For pydantic-settings tests, use `patch.dict(os.environ, {...}, clear=True)` to isolate from system env vars and .env file
- Can access `Settings.model_config["env_prefix"]` directly to test configuration
