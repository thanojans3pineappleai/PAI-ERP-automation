# PAI ERP Employee Automation

Selenium and pytest automation for the PAI ERP employee portal, built with the Page Object Model.

## Structure

- Pages: one page object per employee screen
- Test: 22 tests grouped by feature
- Utilities: shared test data
- conftest.py: Chrome driver fixture

## Setup

    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt

## Run

    python -m pytest
