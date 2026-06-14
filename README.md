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

We recommend:

```bash
pytest --cov=src --cov-branch


pytest --cov-report=html writes htmlcov/index.html