"""Tool to fetch notes for users."""
from langchain.tools import tool
from loguru import logger
import json
from pathlib import Path
from datetime import datetime


@tool
def fetch_notes(user_id: str, limit: int = 5) -> str:
    """Fetch notes for a specific user.
    
    Args:
        user_id: The unique identifier for the user
        limit: Maximum number of notes to retrieve (default: 5)
        
    Returns:
        A JSON string containing the user's notes.
    """
    try:
        logger.info(f"Fetching notes for user_id: {user_id}, limit: {limit}")
        
        # Load notes data
        notes_path = Path("mock_data/notes.json")
        if not notes_path.exists() or notes_path.stat().st_size == 0:
            logger.warning(f"No notes found for user_id: {user_id}")
            return json.dumps({
                "user_id": user_id,
                "notes": [],
                "count": 0
            })
        
        with open(notes_path, "r") as f:
            all_notes = json.load(f)
        
        # Filter notes by user_id
        user_notes = [note for note in all_notes if note.get("user_id") == user_id]
        
        # Sort by created_at descending and limit results
        user_notes.sort(key=lambda x: x.get("created_at", ""), reverse=True)
        user_notes = user_notes[:limit]
        
        logger.success(f"Successfully fetched {len(user_notes)} notes for user_id: {user_id}")
        
        return json.dumps({
            "user_id": user_id,
            "notes": user_notes,
            "count": len(user_notes),
            "limit": limit
        })
        
    except Exception as e:
        logger.error(f"Error fetching notes: {str(e)}")
        return json.dumps({
            "error": str(e),
            "user_id": user_id
        })


