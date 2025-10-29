"""Unit tests for configuration."""
import pytest
from config.config import Settings


class TestConfiguration:
    """Tests for configuration management."""
    
    def test_settings_exist(self):
        """Test that settings can be loaded."""
        settings = Settings()
        
        # Check that required attributes exist
        assert hasattr(settings, "openai_api_key")
        assert hasattr(settings, "log_level")
        assert hasattr(settings, "log_format")
        assert hasattr(settings, "environment")
    
    def test_settings_default_values(self):
        """Test default values for settings."""
        settings = Settings()
        
        # Check default values
        assert settings.log_level == "INFO"
        assert settings.log_format == "colored"
        assert settings.environment == "development"


