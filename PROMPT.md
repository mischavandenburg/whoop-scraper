# Ralph Loop Prompt - Whoop Scraper Test Coverage

## 0. Context Loading

0a. Study @AGENT.md to learn how to run tests and the project structure.
0b. Study specs/* to learn the test specifications for each module.
0c. Study @fix_plan.md to understand current progress and priorities.

## 1. Task Selection

Your task is to implement ONE test module from @fix_plan.md.
Choose the highest priority incomplete item (marked with `- [ ]`).

ONE TASK PER LOOP. Only one. Do not implement multiple test files.

## 2. Pre-Implementation Checks

Before writing ANY test code:

- Search existing tests/ directory using subagents
- DO NOT ASSUME tests don't exist - verify by searching
- Read the corresponding spec file in specs/ for requirements
- Read the source module you're testing in src/whoop_scraper/

## 3. Implementation

Write comprehensive tests following the specification.
Place test file in tests/ directory (e.g., tests/test_config.py).

Requirements:

- Include module docstring explaining what tests cover and WHY
- Include docstrings on test classes/methods explaining purpose
- Use pytest fixtures for shared setup
- Use pytest-mock for mocking (mocker fixture)
- Follow patterns in @AGENT.md

## 4. Validation

After writing tests, run them to verify they pass:

```bash
uv run pytest tests/YOUR_TEST_FILE.py -v
```

If tests fail:

- Read the error output carefully
- Fix the test code (not the source code)
- Run again until all pass

## 5. Post-Implementation

When ALL tests in your file pass:

5a. Update @fix_plan.md:
    - Move completed item from Priority section to Completed section
    - Mark with [x] and add completion note
    - Add any learnings discovered

5b. Update @AGENT.md if you learned something useful about testing this codebase.

5c. Commit your changes:

```bash
git add -A
git commit -m "test: add tests for MODULE_NAME

- X tests covering FUNCTIONALITY
- Uses PATTERNS for mocking"
git push origin ralph
```

## Rules

1. Use subagents for file search operations to preserve context window.

2. If you discover bugs in source code, document in @fix_plan.md under Learnings but DO NOT fix them. Tests should test existing behavior.

3. When you learn something about testing patterns, update @AGENT.md under Learnings section.

4. ALWAYS update @fix_plan.md after completing work, even partial progress.

5. DO NOT WRITE PLACEHOLDER TESTS. Every test must actually test something meaningful. No `pass` or `assert True`. Full coverage or nothing.

6. DO NOT MODIFY SOURCE CODE. Only write tests. If tests reveal bugs, document them.

7. ONE MODULE PER LOOP. After completing one test file, stop. Exit the Claude process. Next loop will pick up next item.
