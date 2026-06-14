# LRU Cache Testing Assignment

[![Tests](https://github.com/anwarmamat/lru-cache/actions/workflows/tests.yml/badge.svg)](https://github.com/anwarmamat/lru-cache/actions/workflows/tests.yml)
[![Coverage](https://raw.githubusercontent.com/anwarmamat/lru-cache/main/.github/badges/coverage.svg)](https://github.com/anwarmamat/lru-cache/actions/workflows/tests.yml)

## Overview

In this assignment, you are given a working implementation of an **LRU Cache**.

Your task is to write a comprehensive test suite using `pytest`.

---

## Learning Goals

- Write unit tests using pytest
- Understand stateful data structures
- Achieve high code coverage (including branch coverage)
- Identify edge cases in real systems

---

## Requirements

You must write tests in `tests/test_lru_cache.py`.

Your tests must achieve:

- ✅ At least 80% line coverage
- ✅ At least 80% branch coverage

## Running the tests

Just run:

```bash
pytest
```

Coverage is configured in `pyproject.toml`, so this automatically measures
line **and** branch coverage and prints a `Missing` column listing any
uncovered lines/branches:

```text
Name               Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------
src/lru_cache.py      23      0      8      0   100%
```

For a browsable, line-by-line view (uncovered lines highlighted in red),
generate the HTML report and open `htmlcov/index.html`:

```bash
pytest --cov-report=html
```

## Continuous integration

Every push and pull request runs the test suite via GitHub Actions
([.github/workflows/tests.yml](.github/workflows/tests.yml)):

- The **Tests** badge above reflects the latest run on `main` (red if any test fails).
- The **Coverage** badge is regenerated from the measured coverage on each
  successful push to `main`.
- On **pull requests**, a bot posts a comment with the coverage table
  (including which lines are missing) and the pass/fail summary.