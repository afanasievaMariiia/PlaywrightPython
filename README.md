# PlaywrightPython

Automated UI and API tests written with Playwright + pytest.

## Project structure

- `Basics/` — introductory Playwright examples
- `Advanced/` — advanced UI scenarios
- `API/` — API tests using `requests`
- `PageObjectModel/` — Page Object Model examples
- `parallel/` — parallel execution examples
- `utils/` — shared helpers

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install --with-deps
```

## Run tests

```bash
pytest
```