"""Unit tests for conversation memory."""
import pytest
from memory.conversation_memory import ConversationMemory
from pathlib import Path
import json


class TestConversationMemory:
    """Tests for ConversationMemory class."""
    
    @pytest.fixture
    def memory(self):
        """Create a memory instance for testing."""
        return ConversationMemory(base_path="test_conversation_history")
    
    @pytest.fixture(autouse=True)
    def cleanup(self):
        """Cleanup test files after each test."""
        yield
        # Clean up test files
        test_path = Path("test_conversation_history")
        if test_path.exists():
            import shutil
            shutil.rmtree(test_path)
    
    def test_add_and_get_message(self, memory):
        """Test adding and retrieving messages."""
        user_id = "TEST_USER_MEMORY"
        text = "Hello, I need help"
        response = "Hello! How can I help you?"
        
        # Add a message
        memory.add_message(
            user_id=user_id,
            text=text,
            response=response,
            account_id="A-001"
        )
        
        # Retrieve messages
        history = memory.get_conversation_history(user_id=user_id)
        
        assert len(history) == 1
        assert history[0]["user_input"] == text
        assert history[0]["agent_response"] == response
        assert history[0]["account_id"] == "A-001"
    
    def test_get_conversation_history_empty(self, memory):
        """Test retrieving history when none exists."""
        user_id = "NO_HISTORY_USER"
        
        history = memory.get_conversation_history(user_id=user_id)
        
        assert isinstance(history, list)
        assert len(history) == 0
    
    def test_conversation_history_limit(self, memory):
        """Test conversation history limit."""
        user_id = "LIMIT_TEST_USER"
        
        # Add multiple messages
        for i in range(15):
            memory.add_message(
                user_id=user_id,
                text=f"Message {i}",
                response=f"Response {i}"
            )
        
        # Retrieve with limit
        history = memory.get_conversation_history(user_id=user_id, limit=5)
        
        assert len(history) == 5
    
    def test_filter_by_account_id(self, memory):
        """Test filtering conversation by account_id."""
        user_id = "FILTER_TEST_USER"
        
        # Add messages for different accounts
        memory.add_message(
            user_id=user_id,
            text="Message 1",
            response="Response 1",
            account_id="A-001"
        )
        
        memory.add_message(
            user_id=user_id,
            text="Message 2",
            response="Response 2",
            account_id="A-002"
        )
        
        # Retrieve filtered by account
        history = memory.get_conversation_history(
            user_id=user_id,
            account_id="A-001"
        )
        
        assert len(history) == 1
        assert history[0]["account_id"] == "A-001"
    
    def test_clear_history(self, memory):
        """Test clearing conversation history."""
        user_id = "CLEAR_TEST_USER"
        
        # Add a message
        memory.add_message(
            user_id=user_id,
            text="Test message",
            response="Test response"
        )
        
        # Clear history
        success = memory.clear_history(user_id=user_id)
        
        assert success is True
        
        # Verify history is cleared
        history = memory.get_conversation_history(user_id=user_id)
        assert len(history) == 0


