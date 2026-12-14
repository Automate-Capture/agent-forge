# Installation

AgentForge is not on PyPI and is not an installable package: `agent.py`, `environment.py` and `main.py` are plain modules in the repository root. (A package named `agentforge` on PyPI is a different project.) Run it from a clone.

## Requirements

- Python 3.10 or later
- No other dependencies

## From source

```bash
git clone https://github.com/Automate-Capture/agent-forge.git
cd agent-forge
python main.py
```

## Tests

The 22 unit tests in `test_agent.py` need pytest:

```bash
pip install pytest
pytest
```
