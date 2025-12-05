# Contributing to my-ai-lib-lena

Thank you for your interest in contributing to my-ai-lib-lena! This document provides guidelines and information for contributors.

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How to Contribute](#how-to-contribute)
3. [Development Setup](#development-setup)
4. [Coding Standards](#coding-standards)
5. [Testing](#testing)
6. [Documentation](#documentation)
7. [Pull Request Process](#pull-request-process)
8. [Release Process](#release-process)

---

## Code of Conduct

### Our Pledge

We are committed to making participation in this project a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, sex characteristics, gender identity and expression, level of experience, education, socio-economic status, nationality, personal appearance, race, religion, or sexual identity and orientation.

### Expected Behavior

- Use welcoming and inclusive language
- Be respectful of differing viewpoints and experiences
- Gracefully accept constructive criticism
- Focus on what is best for the community
- Show empathy towards other community members

### Unacceptable Behavior

- Trolling, insulting/derogatory comments, and personal or political attacks
- Public or private harassment
- Publishing others' private information without explicit permission
- Other conduct which could reasonably be considered inappropriate in a professional setting

---

## How to Contribute

### Types of Contributions

We welcome several types of contributions:

1. **🐛 Bug Reports**: Found a bug? Let us know!
2. **💡 Feature Requests**: Have an idea for improvement?
3. **📝 Documentation**: Help improve our docs
4. **🔧 Code**: Submit bug fixes or new features
5. **🧪 Testing**: Help us test new features
6. **🎨 Examples**: Share interesting use cases

### Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/my-ai-lib-lena.git
   cd my-ai-lib-lena
   ```
3. **Create a branch** for your contribution:
   ```bash
   git checkout -b feature/your-feature-name
   ```

---

## Development Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git
- A text editor or IDE

### Installation for Development

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/my-ai-lib-lena.git
   cd my-ai-lib-lena
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # Development dependencies
   ```

4. **Install in editable mode:**
   ```bash
   pip install -e .
   ```

5. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

### Development Dependencies

Create a `requirements-dev.txt` file with development tools:

```txt
pytest>=7.0.0
pytest-cov>=4.0.0
black>=23.0.0
flake8>=6.0.0
mypy>=1.0.0
sphinx>=6.0.0
pre-commit>=3.0.0
twine>=4.0.0
```

---

## Coding Standards

### Python Style Guide

We follow PEP 8 with some modifications:

- **Line length**: 88 characters (Black default)
- **Imports**: Use absolute imports, group them logically
- **Naming**: 
  - Functions and variables: `snake_case`
  - Classes: `PascalCase`
  - Constants: `UPPER_SNAKE_CASE`

### Code Formatting

We use **Black** for code formatting:

```bash
# Format all Python files
black .

# Check formatting without making changes
black --check .
```

### Linting

We use **flake8** for linting:

```bash
# Run linting
flake8 src/ tests/

# Configuration in setup.cfg
[flake8]
max-line-length = 88
extend-ignore = E203, W503
exclude = venv/, build/, dist/
```

### Type Hints

We encourage type hints for better code documentation:

```python
from typing import Optional, List, Dict, Any

def get_response(prompt: str, max_tokens: Optional[int] = None) -> str:
    """Get AI response with optional token limit."""
    pass

def process_batch(prompts: List[str]) -> Dict[str, Any]:
    """Process multiple prompts and return results."""
    pass
```

### Pre-commit Hooks

Set up pre-commit hooks to ensure code quality:

```bash
# Install pre-commit
pip install pre-commit

# Set up the git hook scripts
pre-commit install

# Run against all files
pre-commit run --all-files
```

Create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
        language_version: python3

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.3.0
    hooks:
      - id: mypy
        additional_dependencies: [types-requests]
```

---

## Testing

### Test Framework

We use **pytest** for testing. Tests should be placed in the `tests/` directory.

### Test Structure

```
tests/
├── __init__.py
├── test_core.py          # Test core functionality
├── test_formatting.py    # Test response formatting
├── test_integration.py   # Integration tests
├── test_errors.py        # Error handling tests
└── conftest.py          # Shared test fixtures
```

### Writing Tests

```python
import pytest
from unittest.mock import patch, MagicMock
from my_ai_lib import get_response, format_response

class TestGetResponse:
    """Test the get_response function."""
    
    @patch('my_ai_lib.core.requests.post')
    def test_successful_response(self, mock_post):
        """Test successful API response."""
        # Mock the API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'choices': [{'message': {'content': 'Test response'}}]
        }
        mock_post.return_value = mock_response
        
        result = get_response("Test prompt")
        assert result == "Test response"
        
    def test_empty_prompt(self):
        """Test handling of empty prompt."""
        result = get_response("")
        assert result.startswith("Error:")
        
    @pytest.mark.parametrize("prompt,expected", [
        ("Hello", str),
        ("What is AI?", str),
        ("Long prompt " * 100, str),
    ])
    def test_various_prompts(self, prompt, expected):
        """Test various prompt types."""
        with patch('my_ai_lib.core.requests.post') as mock_post:
            # Setup mock response
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.json.return_value = {
                'choices': [{'message': {'content': 'Response'}}]
            }
            mock_post.return_value = mock_response
            
            result = get_response(prompt)
            assert isinstance(result, expected)

class TestFormatResponse:
    """Test the format_response function."""
    
    def test_basic_formatting(self):
        """Test basic response formatting."""
        input_text = "hello world"
        result = format_response(input_text)
        # Add specific formatting assertions
        assert isinstance(result, str)
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=my_ai_lib

# Run specific test file
pytest tests/test_core.py

# Run with verbose output
pytest -v

# Run and show coverage report
pytest --cov=my_ai_lib --cov-report=html
```

### Test Coverage

Aim for at least 80% test coverage:

```bash
# Generate coverage report
pytest --cov=my_ai_lib --cov-report=term-missing

# Generate HTML coverage report
pytest --cov=my_ai_lib --cov-report=html
open htmlcov/index.html
```

---

## Documentation

### Documentation Standards

- Use clear, concise language
- Provide code examples for all public functions
- Include docstrings for all modules, classes, and functions
- Update documentation when making changes

### Docstring Format

We use Google-style docstrings:

```python
def get_response(prompt: str, max_tokens: Optional[int] = None) -> str:
    """Get AI response for a given prompt.
    
    This function sends a prompt to the AI model and returns the generated
    response. It handles errors gracefully and provides informative error
    messages when issues occur.
    
    Args:
        prompt: The text prompt to send to the AI model. Should be clear
            and specific for best results.
        max_tokens: Optional maximum number of tokens in the response.
            Defaults to None (uses model default).
    
    Returns:
        The AI-generated response text. If an error occurs, returns an
        error message starting with "Error:".
    
    Raises:
        ValueError: If prompt is None or not a string.
        ConnectionError: If unable to connect to the AI service.
    
    Example:
        >>> response = get_response("What is machine learning?")
        >>> print(response)
        Machine learning is a subset of artificial intelligence...
        
        >>> response = get_response("Tell me a joke", max_tokens=50)
        >>> print(len(response.split()))
        15
    """
    pass
```

### Building Documentation

We use **Sphinx** for documentation:

```bash
# Install Sphinx
pip install sphinx sphinx-rtd-theme

# Initialize docs (first time only)
sphinx-quickstart docs

# Build documentation
cd docs
make html

# View documentation
open _build/html/index.html
```

---

## Pull Request Process

### Before Submitting

1. **Update tests** for any new functionality
2. **Update documentation** as needed
3. **Run the full test suite** and ensure all tests pass
4. **Check code formatting** with Black and flake8
5. **Update CHANGELOG.md** with your changes

### PR Guidelines

1. **Create descriptive title**: Use present tense ("Add feature" not "Added feature")
2. **Write clear description**: Explain what changes and why
3. **Reference issues**: Link to related issues using "Fixes #123"
4. **Keep changes focused**: One feature/fix per PR
5. **Include tests**: Add or update tests for your changes

### PR Template

```markdown
## Description
Brief description of changes made.

## Type of Change
- [ ] Bug fix (non-breaking change that fixes an issue)
- [ ] New feature (non-breaking change that adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] All existing tests pass
- [ ] New tests added for new functionality
- [ ] Manual testing performed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] CHANGELOG.md updated

## Screenshots (if applicable)
Add screenshots to help explain your changes.
```

### Review Process

1. **Automated checks** must pass (CI/CD pipeline)
2. **Code review** by maintainer(s)
3. **Testing** in development environment
4. **Approval** by project maintainer
5. **Merge** into main branch

---

## Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- **MAJOR** (1.0.0): Breaking changes
- **MINOR** (0.1.0): New features, backwards compatible
- **PATCH** (0.0.1): Bug fixes, backwards compatible

### Release Steps

1. **Update version** in `setup.py` and `__init__.py`
2. **Update CHANGELOG.md** with release notes
3. **Create release commit**: `git commit -m "Release v0.1.1"`
4. **Create git tag**: `git tag v0.1.1`
5. **Push changes**: `git push && git push --tags`
6. **Build package**: `python setup.py sdist bdist_wheel`
7. **Upload to PyPI**: `twine upload dist/*`
8. **Create GitHub release** with release notes

### Automated Release

Consider setting up GitHub Actions for automated releases:

```yaml
# .github/workflows/release.yml
name: Release

on:
  push:
    tags:
      - 'v*'

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    - name: Install dependencies
      run: |
        pip install build twine
    - name: Build package
      run: python -m build
    - name: Publish to PyPI
      env:
        TWINE_USERNAME: __token__
        TWINE_PASSWORD: ${{ secrets.PYPI_API_TOKEN }}
      run: twine upload dist/*
```

---

## Getting Help

### Communication Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: General questions and community chat
- **Email**: lena@example.com (for private/security issues)

### Resources

- **Documentation**: [Read the Docs link]
- **API Reference**: [API documentation link]
- **Examples**: See `docs/EXAMPLES.md`
- **Changelog**: See `CHANGELOG.md`

---

## Recognition

Contributors will be recognized in:

- **README.md**: Contributors section
- **CHANGELOG.md**: Release notes
- **Documentation**: About page
- **GitHub**: Contributors graph

Thank you for contributing to my-ai-lib-lena! 🚀