"""Pytest configuration and fixtures."""
import pytest
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def mock_account_data():
    """Mock account data for testing."""
    return {
        "account_id": "A-011977763",
        "account_name": "Acme Corporation",
        "account_type": "Enterprise",
        "industry": "Manufacturing",
        "status": "Active"
    }


@pytest.fixture
def mock_facility_data():
    """Mock facility data for testing."""
    return {
        "facility_id": "F-001",
        "account_id": "A-011977763",
        "facility_name": "Acme Headquarters",
        "city": "Chicago",
        "state": "IL",
        "status": "Operational"
    }


@pytest.fixture
def sample_user_request():
    """Sample user request for testing."""
    from app.main import UserRequest
    return UserRequest(
        text="Show me account details for A-011977763",
        user_id="USER-001",
        title="Account Query",
        account_id="A-011977763"
    )


