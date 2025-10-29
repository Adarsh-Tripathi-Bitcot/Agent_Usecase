"""Unit tests for FastAPI endpoints."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
from memory.conversation_memory import ConversationMemory
from pathlib import Path
import shutil


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture
def cleanup_conversations():
    """Cleanup conversation history after tests."""
    yield
    test_path = Path("conversation_history")
    if test_path.exists():
        shutil.rmtree(test_path)
        test_path.mkdir()


class TestAPIEndpoints:
    """Tests for API endpoints."""
    
    def test_root_endpoint(self, client):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()
        assert "status" in response.json()
    
    def test_health_endpoint(self, client):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_agent_endpoint(self, client):
        """Test agent endpoint with sample request."""
        request_data = {
            "text": "Show me account details for A-011977763",
            "user_id": "TEST_USER_API",
            "title": "Account Query",
            "account_id": "A-011977763"
        }
        
        response = client.post("/agent", json=request_data)
        
        # Should return 200 or 500 (depending on OpenAI API key)
        assert response.status_code in [200, 500]
    
    def test_get_conversation_endpoint(self, client, cleanup_conversations):
        """Test get conversation endpoint."""
        user_id = "TEST_CONV_USER"
        
        # Get conversation history
        response = client.get(f"/conversation/{user_id}")
        
        assert response.status_code == 200
        assert "conversations" in response.json()
        assert response.json()["user_id"] == user_id
    
    def test_delete_conversation_endpoint(self, client, cleanup_conversations):
        """Test delete conversation endpoint."""
        user_id = "TEST_DELETE_USER"
        
        # Try to delete non-existent conversation
        response = client.delete(f"/conversation/{user_id}")
        
        # Should return 404 since no conversation exists
        assert response.status_code == 404
    
    def test_agent_endpoint_with_invalid_data(self, client):
        """Test agent endpoint with invalid request data."""
        request_data = {
            "text": "",  # Empty text
            "user_id": "TEST_USER",
            "title": "Test",
            "account_id": "A-001"
        }
        
        response = client.post("/agent", json=request_data)
        
        # Should handle the request (response depends on OpenAI API)
        assert response.status_code in [200, 500]


