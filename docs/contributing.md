# Contributing

## Development setup

The project is plain modules in the repository root and has no installable package, so a clone and pytest are enough:

```bash
git clone https://github.com/Automate-Capture/agent-forge.git
cd agent-forge
pip install pytest
```

## Running tests

```bash
pytest
```

The 22 tests are in `test_agent.py`.

## Code style

- Follow PEP 8 conventions
- Add type hints to function signatures
- Write docstrings for public functions
- Include unit tests for new functionality

## Pull request process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Make your changes with tests
4. Run the test suite: `pytest`
5. Commit with a descriptive message
6. Push and open a Pull Request

## Reporting issues

Please include:

- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
