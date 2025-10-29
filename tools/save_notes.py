"""Tool to save notes for users."""
from langchain.tools import tool
from loguru import logger
import json
from pathlib import Path
from datetime import datetime


@tool
def save_notes(user_id: str, notes: str) -> str:
    """Save notes for a specific user.
    
    Args:
        user_id: The unique identifier for the user
        notes: The notes content to be saved
        
    Returns:
        A confirmation message with the saved note details.
    """
    try:
        logger.info(f"Saving notes for user_id: {user_id}")
        
        # Load existing notes
        notes_path = Path("mock_data/notes.json")
        if notes_path.exists() and notes_path.stat().st_size > 0:
            with open(notes_path, "r") as f:
                all_notes = json.load(f)
        else:
            all_notes = []
        
        # Create new note entry
        note_entry = {
            "user_id": user_id,
            "notes": notes,
            "created_at": datetime.now().isoformat(),
            "note_id": f"NOTE-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        }
        
        all_notes.append(note_entry)
        
        # Save updated notes
        with open(notes_path, "w") as f:
            json.dump(all_notes, f, indent=2)
        
        logger.success(f"Successfully saved notes for user_id: {user_id}")
        
        return json.dumps({
            "status": "success",
            "message": "Notes saved successfully",
            "user_id": user_id,
            "note_id": note_entry["note_id"],
            "created_at": note_entry["created_at"]
        })
        
    except Exception as e:
        logger.error(f"Error saving notes: {str(e)}")
        return json.dumps({
            "status": "error",
            "error": str(e),
            "user_id": user_id
        })


