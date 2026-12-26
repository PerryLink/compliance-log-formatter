# Contributing to compliance-log-formatter

Thank you for your interest in contributing to compliance-log-formatter!

## Project Status

This is currently a **personal project** maintained by [PerryLink](https://github.com/PerryLink). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

## How to Report Issues

If you encounter a bug or have a feature request:

1. **Check existing issues** first to avoid duplicates
2. **Create a new issue** with a clear title and description
3. **Include relevant information**:
   - Python version
   - Operating system
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Error messages or logs

## Development Environment Setup

### Prerequisites

- Python 3.10 or higher
- pip or Poetry for dependency management

### Setup Steps

1. **Fork and clone the repository**

```bash
git clone https://github.com/PerryLink/compliance-log-formatter.git
cd compliance-log-formatter
```

2. **Install dependencies**

Using pip:
```bash
pip install -e .
pip install pytest pytest-cov
```

Using Poetry:
```bash
poetry install
```

3. **Verify installation**

```bash
# Run tests
pytest tests/

# Run the CLI demo
python -m compliance_log_formatter --demo
```

## Code Standards

### Python Style Guide

This project follows **PEP 8** - the official Python style guide.

Key points:
- Use 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black formatter standard)
- Use descriptive variable names
- Add docstrings to all public functions and classes
- Use type hints where appropriate

### Code Quality Tools

We recommend using:
- **black** for code formatting
- **flake8** for linting
- **mypy** for type checking

```bash
# Format code
black src/ tests/

# Check linting
flake8 src/ tests/

# Type checking
mypy src/
```

## Testing

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage report
pytest --cov=compliance_log_formatter --cov-report=html

# Run specific test file
pytest tests/test_core.py
```

### Writing Tests

- Place tests in the `tests/` directory
- Name test files with `test_` prefix
- Name test functions with `test_` prefix
- Use descriptive test names that explain what is being tested
- Include both positive and negative test cases

Example:
```python
def test_compliance_formatter_with_all_fields():
    """Test formatter with all required fields present"""
    # Test implementation
```

## Pull Request Process

### Before Submitting

1. **Create a new branch** for your changes
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes** following the code standards

3. **Add tests** for new functionality

4. **Run tests** to ensure everything passes
```bash
pytest tests/
```

5. **Update documentation** if needed (README.md, docstrings)

### Submitting a Pull Request

1. **Push your branch** to your fork
```bash
git push origin feature/your-feature-name
```

2. **Create a Pull Request** on GitHub with:
   - Clear title describing the change
   - Description of what was changed and why
   - Reference to any related issues (e.g., "Fixes #123")
   - Screenshots or examples if applicable

3. **Wait for review** - the maintainer will review your PR and may request changes

### PR Guidelines

- Keep PRs focused on a single feature or bug fix
- Write clear commit messages
- Ensure all tests pass
- Update documentation as needed
- Be responsive to feedback

## Commit Message Format

Use clear, descriptive commit messages:

```
Add feature: brief description

More detailed explanation if needed.

Fixes #123
```

Examples:
- `Fix: Handle missing user_id field gracefully`
- `Add: Support for custom timestamp format`
- `Docs: Update installation instructions`
- `Test: Add tests for error handling`

## Code Review Process

1. The maintainer will review your PR within a few days
2. Feedback will be provided as comments on the PR
3. Make requested changes and push updates
4. Once approved, the PR will be merged

## Questions?

If you have questions about contributing:
- Open an issue with the "question" label
- Contact the maintainer: novelnexusai@outlook.com

## License

By contributing to this project, you agree that your contributions will be licensed under the Apache License 2.0.

---

Thank you for contributing to compliance-log-formatter! 🎉
