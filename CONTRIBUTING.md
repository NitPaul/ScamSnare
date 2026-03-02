# Contributing to ScamSnare

Thank you for your interest in contributing! This project aims to be an educational cybersecurity awareness tool, and we welcome contributions that align with this mission.

## How to Contribute

### Reporting Bugs

1. Check existing [Issues](../../issues) to avoid duplicates
2. Open a new issue with a clear title and description
3. Include steps to reproduce, expected behavior, and actual behavior
4. Add your environment details (OS, Python version, browser)

### Suggesting Features

1. Open an issue with the `enhancement` label
2. Describe the feature and its use case
3. Explain how it aligns with the project's educational mission

### Submitting Changes

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes following the code style guidelines below
4. Write or update tests as needed
5. Run the test suite: `python -m pytest tests/ -v`
6. Run the linter: `python -m flake8 app/ --max-line-length=120`
7. Commit with a clear message: `git commit -m "feat: add session export feature"`
8. Push and open a Pull Request

## Code Style

- Follow [PEP 8](https://pep8.org/) guidelines
- Maximum line length: 120 characters
- Use type hints where practical
- Write docstrings for all public functions and classes
- Use meaningful variable and function names

## Commit Convention

Follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` — New feature
- `fix:` — Bug fix
- `docs:` — Documentation changes
- `style:` — Code style changes (formatting, etc.)
- `refactor:` — Code refactoring
- `test:` — Adding or updating tests
- `chore:` — Maintenance tasks

## Code of Conduct

Be respectful and constructive. This is an educational project — harassment or promotion of illegal activities will not be tolerated.

---

*Thank you for helping make ScamSnare better! 🛡️*
