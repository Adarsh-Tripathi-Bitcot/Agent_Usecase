"""Conversation memory management for maintaining conversation history."""
from typing import List, Dict, Any, Optional
from pathlib import Path
import json
from loguru import logger
from datetime import datetime


class ConversationMemory:
    """Manages conversation history for users."""
    
    def __init__(self, base_path: str = "conversation_history"):
        """Initialize conversation memory.
        
        Args:
            base_path: Base directory path for storing conversation history
        """
        self.base_path = Path(base_path)
        self.base_path.mkdir(exist_ok=True)
        logger.info(f"ConversationMemory initialized with base_path: {base_path}")
    
    def get_conversation_history(
        self, 
        user_id: str, 
        account_id: Optional[str] = None,
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """Retrieve conversation history for a user.
        
        Args:
            user_id: The unique identifier for the user
            account_id: Optional account identifier to filter conversations
            limit: Maximum number of recent messages to retrieve
            
        Returns:
            List of conversation messages
        """
        try:
            file_path = self.base_path / f"{user_id}.json"
            
            if not file_path.exists():
                logger.info(f"No conversation history found for user_id: {user_id}")
                return []
            
            with open(file_path, "r") as f:
                data = json.load(f)
            
            conversations = data.get("conversations", [])
            
            # Filter by account_id if provided
            if account_id:
                conversations = [
                    conv for conv in conversations 
                    if conv.get("account_id") == account_id
                ]
            
            # Return last N messages
            conversations = conversations[-limit:] if limit else conversations
            
            logger.info(f"Retrieved {len(conversations)} conversation messages for user_id: {user_id}")
            return conversations
            
        except Exception as e:
            logger.error(f"Error retrieving conversation history: {str(e)}")
            return []
    
    def add_message(
        self, 
        user_id: str,
        text: str,
        response: str,
        account_id: Optional[str] = None,
        card_key: Optional[str] = None
    ) -> None:
        """Add a message to the conversation history.
        
        Args:
            user_id: The unique identifier for the user
            text: User's input text
            response: Agent's response
            account_id: Optional account identifier
            card_key: Optional card key for UI rendering
        """
        try:
            file_path = self.base_path / f"{user_id}.json"
            
            # Load existing data
            if file_path.exists():
                with open(file_path, "r") as f:
                    data = json.load(f)
            else:
                data = {"user_id": user_id, "conversations": []}
            
            # Create new message entry
            message = {
                "timestamp": datetime.now().isoformat(),
                "user_input": text,
                "agent_response": response,
                "account_id": account_id,
                "card_key": card_key
            }
            
            data["conversations"].append(message)
            data["last_updated"] = datetime.now().isoformat()
            
            # Save updated data
            with open(file_path, "w") as f:
                json.dump(data, f, indent=2)
            
            logger.info(f"Added message to conversation history for user_id: {user_id}")
            
        except Exception as e:
            logger.error(f"Error adding message to conversation history: {str(e)}")
    
    def clear_history(self, user_id: str) -> bool:
        """Clear conversation history for a user.
        
        Args:
            user_id: The unique identifier for the user
            
        Returns:
            True if successful, False otherwise
        """
        try:
            file_path = self.base_path / f"{user_id}.json"
            
            if file_path.exists():
                file_path.unlink()
                logger.info(f"Cleared conversation history for user_id: {user_id}")
                return True
            else:
                logger.warning(f"No conversation history found for user_id: {user_id}")
                return False
                
        except Exception as e:
            logger.error(f"Error clearing conversation history: {str(e)}")
            return False


# Global instance
conversation_memory = ConversationMemory()


