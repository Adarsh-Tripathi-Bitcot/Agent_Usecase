# Testing Documentation

## Overview

The project includes comprehensive unit tests for all major components using pytest. Tests cover tools, memory management, API endpoints, and configuration.

## Running Tests

### Run All Tests

```bash
pytest
```

### Run Tests with Coverage

```bash
pytest --cov=. --cov-report=html
```

### Run Specific Test File

```bash
pytest tests/test_tools.py
```

### Run Specific Test Function

```bash
pytest tests/test_tools.py::TestFetchAccountDetails::test_fetch_account_details_success
```

### Run Tests Verbosely

```bash
pytest -v
```

### Run Tests with Output

```bash
pytest -s
```

## Test Coverage

### Generate HTML Coverage Report

```bash
pytest --cov=. --cov-report=html
```

Open `htmlcov/index.html` in a browser to view the coverage report.

### Generate XML Coverage Report

```bash
pytest --cov=. --cov-report=xml
```

### Coverage Summary

```bash
pytest --cov=. --cov-report=term-missing
```

## Test Files

### 1. test_tools.py

Tests for LangGraph tools:
- **TestFetchAccountDetails**: Account details retrieval
  - Success scenario
  - Not found scenario
- **TestFetchFacilityDetails**: Facility details retrieval
  - Success scenario
  - Not found scenario
- **TestSaveNotes**: Note saving functionality
  - Successful save
  - Special characters handling
- **TestFetchNotes**: Note retrieval
  - Empty notes scenario
  - Notes with data scenario

### 2. test_memory.py

Tests for conversation memory management:
- **TestConversationMemory**: Memory operations
  - Add and retrieve messages
  - Empty history retrieval
  - History limit enforcement
  - Account filtering
  - Clear history

### 3. test_api.py

Tests for FastAPI endpoints:
- **TestAPIEndpoints**: API endpoint validation
  - Root endpoint
  - Health check endpoint
  - Agent endpoint
  - Get conversation endpoint
  - Delete conversation endpoint
  - Invalid data handling

### 4. test_config.py

Tests for configuration management:
- **TestConfiguration**: Settings validation
  - Settings existence
  - Default values

## Fixtures

### Pytest Fixtures (conftest.py)

- **mock_account_data**: Mock account data for testing
- **mock_facility_data**: Mock facility data for testing
- **sample_user_request**: Sample UserRequest for API tests

## Test Data

### Mock Data Location

Mock data files in `mock_data/`:
- `accounts.json`: Account information
- `facilities.json`: Facility information
- `notes.json`: User notes (initially empty)
- `conversations.json`: Conversation history

## Writing New Tests

### Test Structure

```python
import pytest

class TestComponent:
    """Tests for Component."""
    
    def test_feature_success(self):
        """Test successful scenario."""
        # Arrange
        input_data = "test"
        
        # Act
        result = function_under_test(input_data)
        
        # Assert
        assert result == expected_output
```

### Test Naming Conventions

- Test classes: `TestComponentName`
- Test functions: `test_feature_scenario`
- Example: `test_fetch_account_details_success`

### Assertions

Use descriptive assertions:

```python
# Good
assert result["status"] == "success"
assert len(data["items"]) > 0

# Bad
assert result
assert data
```

## Continuous Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest --cov=. --cov-report=xml
```

## Common Issues

### Issue: Tests fail due to missing .env

**Solution**: Create a `.env` file with required environment variables:
```env
OPENAI_API_KEY=test_key
LOG_LEVEL=INFO
LOG_FORMAT=colored
ENVIRONMENT=development
```

### Issue: Import errors

**Solution**: Ensure you're running tests from the project root directory:
```bash
cd /path/to/Agent_Usecase_2
pytest
```

### Issue: Test data conflicts

**Solution**: Tests use isolated test data directories that are automatically cleaned up.

## Test Output

### Example Test Run

```
======================== test session starts ========================
platform linux -- Python 3.9.x
collected 15 items

tests/test_tools.py ........................ [ 15%]
tests/test_memory.py .........            [ 60%]
tests/test_api.py .....                   [ 80%]
tests/test_config.py .                    [ 86%]

======================== 15 passed in 2.34s =======================
```

### With Coverage

```
======================== test session starts ========================
platform linux -- Python 3.9.x
collected 15 items

tests/test_tools.py ........................ [ 15%]
tests/test_memory.py .........            [ 60%]
tests/test_api.py .....                   [ 80%]
tests/test_config.py .                    [ 86%]

---------- coverage: platform linux, python 3.9.x -----------
Name                     Stmts   Miss  Cover   Missing
----------------------------------------------------------
app/main.py                 45      5    89%
tools/fetch_account.py     30      0   100%
tools/fetch_facility.py     30      0   100%
memory/conversation.py      80     10    88%
----------------------------------------------------------
TOTAL                       185     15    92%
======================== 15 passed in 2.40s =======================
```

## Best Practices

1. **Write isolated tests**: Each test should be independent
2. **Use fixtures**: Share common test data via fixtures
3. **Clean up**: Tests should clean up after themselves
4. **Test edge cases**: Include error scenarios
5. **Keep tests readable**: Use descriptive names and comments
6. **Maintain coverage**: Aim for high code coverage

## Debugging Tests

### Run with PDB

```bash
pytest --pdb
```

### Run with Print Statements

```bash
pytest -s
```

### Run Single Test with Full Output

```bash
pytest tests/test_tools.py::TestFetchAccountDetails::test_fetch_account_details_success -v -s
```


