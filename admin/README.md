# PAI ERP Admin Automation

Selenium and pytest automation for the PAI ERP admin portal, built with the Page Object Model.

## Structure

- Pages: one page object per admin screen
- Test: 22 tests grouped by feature
- Utilities: shared test data read from .env
- conftest.py: Chrome driver fixture

## Setup

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

Put the admin password in .env as ADMIN_PASSWORD.

## Run

    pytest
