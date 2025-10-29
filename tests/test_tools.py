"""Unit tests for tools."""
import pytest
import json
from pathlib import Path
from tools.fetch_account_details import fetch_account_details
from tools.fetch_facility_details import fetch_facility_details
from tools.save_notes import save_notes
from tools.fetch_notes import fetch_notes


class TestFetchAccountDetails:
    """Tests for fetch_account_details tool."""
    
    def test_fetch_account_details_success(self):
        """Test successful account retrieval."""
        result = fetch_account_details.invoke({"account_id": "A-011977763"})
        data = json.loads(result)
        assert data["account_id"] == "A-011977763"
        assert data["account_name"] == "Acme Corporation"
    
    def test_fetch_account_details_not_found(self):
        """Test account not found scenario."""
        result = fetch_account_details.invoke({"account_id": "A-999999999"})
        data = json.loads(result)
        assert "error" in data
        assert data["account_id"] == "A-999999999"


class TestFetchFacilityDetails:
    """Tests for fetch_facility_details tool."""
    
    def test_fetch_facility_details_success(self):
        """Test successful facility retrieval."""
        result = fetch_facility_details.invoke({"facility_id": "F-001"})
        data = json.loads(result)
        assert data["facility_id"] == "F-001"
        assert data["facility_name"] == "Acme Headquarters"
    
    def test_fetch_facility_details_not_found(self):
        """Test facility not found scenario."""
        result = fetch_facility_details.invoke({"facility_id": "F-999"})
        data = json.loads(result)
        assert "error" in data
        assert data["facility_id"] == "F-999"


class TestSaveNotes:
    """Tests for save_notes tool."""
    
    def test_save_notes_success(self):
        """Test successful note save."""
        user_id = "TEST_USER_001"
        notes = "This is a test note"
        
        result = save_notes.invoke({"user_id": user_id, "notes": notes})
        data = json.loads(result)
        
        assert data["status"] == "success"
        assert data["user_id"] == user_id
        assert "note_id" in data
    
    def test_save_notes_with_special_characters(self):
        """Test saving notes with special characters."""
        user_id = "TEST_USER_002"
        notes = "Special chars: !@#$%^&*()"
        
        result = save_notes.invoke({"user_id": user_id, "notes": notes})
        data = json.loads(result)
        
        assert data["status"] == "success"


class TestFetchNotes:
    """Tests for fetch_notes tool."""
    
    def test_fetch_notes_empty(self):
        """Test fetching notes when none exist."""
        user_id = "NO_NOTES_USER"
        result = fetch_notes.invoke({"user_id": user_id, "limit": 5})
        data = json.loads(result)
        
        assert data["user_id"] == user_id
        assert isinstance(data["notes"], list)
    
    def test_fetch_notes_with_data(self):
        """Test fetching notes after saving."""
        user_id = "TEST_USER_003"
        notes = "Test note for retrieval"
        
        # Save a note first
        save_notes.invoke({"user_id": user_id, "notes": notes})
        
        # Fetch notes
        result = fetch_notes.invoke({"user_id": user_id, "limit": 5})
        data = json.loads(result)
        
        assert data["user_id"] == user_id
        assert len(data["notes"]) >= 1


