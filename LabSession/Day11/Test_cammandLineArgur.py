"""
==================== PYTEST COMMAND CHEAT SHEET ====================

BASIC RUN
-------------------------------------------------
pytest
# Run all tests in project

pytest test_case1.py
# Run all tests in one file

pytest login.py::test_valid_login
# Run specific test inside file

pytest tests/api/
# Run all tests inside a folder


OUTPUT CONTROL
-------------------------------------------------
pytest -v
# Verbose output (show test names)

pytest -vv
# More detailed verbose

pytest -q
# Quiet mode (minimal output)

pytest -s
# Show print() statements

pytest -vv -s test_case.py
# Detailed output + print statements


KEYWORD SEARCH
-------------------------------------------------
pytest -k login
# Run tests containing keyword "login"

pytest -k "login and not logout"
# Run login but exclude logout


MARKERS
-------------------------------------------------
pytest -m smoke
# Run smoke tests only

pytest -m "smoke and api"
# Run smoke AND api tests

pytest -m "not regression"
# Exclude regression tests


FAILURE CONTROL
-------------------------------------------------
pytest -x
# Stop after first failure

pytest --maxfail=2
# Stop after 2 failures

pytest --lf
# Run last failed tests

pytest --ff
# Run failed tests first


REPORTS
-------------------------------------------------
pip install pytest-html

pytest --html=report.html
# Generate HTML report

pytest --junitxml=report.xml
# Jenkins compatible report


PARALLEL EXECUTION
-------------------------------------------------
pip install pytest-xdist

pytest -n 4
# Run tests in 4 parallel workers

pytest -n auto
# Use CPU cores automatically


DEBUGGING
-------------------------------------------------
pytest --pdb
# Open debugger on failure

pytest --trace
# Start debugger at test start

pytest --tb=short
# Short traceback

pytest --tb=line
# One line error

pytest --tb=no
# Hide traceback


FIXTURE / SETUP INFO
-------------------------------------------------
pytest --fixtures
# List all fixtures

pytest --setup-show
# Show setup/teardown order

pytest --setup-plan
# Show execution plan only


COLLECTION OPTIONS
-------------------------------------------------
pytest --collect-only
# List tests without running

pytest --ignore=tests/slow
# Ignore a folder

pytest --deselect=file.py::test_name
# Skip specific test


SKIP / XFAIL INFO
-------------------------------------------------
pytest -rs
# Show skipped reason

pytest -rx
# Show xfail reason


CACHE
-------------------------------------------------
pytest --cache-clear
# Clear pytest cache


LOGGING
-------------------------------------------------
pytest --log-cli-level=INFO
# Show logs in console


MOST COMMON DAILY COMMANDS
-------------------------------------------------
pytest -v -s
pytest -k login
pytest -m smoke
pytest --lf
pytest -x
pytest --html=report.html
pytest -n auto

=================================================
"""
