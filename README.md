# Login Automation - Demo

## What
Selenium + pytest example for automating login on https://practicetestautomation.com

## How to run locally
1. Create virtual env: `python -m venv venv && source venv/bin/activate` (or use Windows activate)
2. Install: `pip install -r requirements.txt`
3. Run tests: `pytest -v --html=report.html`

## CI
A `Jenkinsfile` is included to run tests on Jenkins.
