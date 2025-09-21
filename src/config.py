"""
Configuration management for the Gemini CLI.
"""
import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for Gemini CLI."""
    
    def __init__(self):
        self.api_key: Optional[str] = os.getenv('GEMINI_API_KEY')
        self.default_voice_rate: int = int(os.getenv('VOICE_RATE', '200'))
        self.default_voice_volume: float = float(os.getenv('VOICE_VOLUME', '0.8'))
        self.enable_tts: bool = os.getenv('ENABLE_TTS', 'true').lower() == 'true'
        self.stream_responses: bool = os.getenv('STREAM_RESPONSES', 'true').lower() == 'true'
    
    def validate(self) -> bool:
        """Validate that required configuration is present."""
        if not self.api_key:
            print("❌ Error: GEMINI_API_KEY environment variable not set!")
            print("Please set your Google Gemini API key:")
            print("export GEMINI_API_KEY='your-api-key-here'")
            return False
        return True
    
    @staticmethod
    def create_env_template() -> str:
        """Create a template for .env file."""
        return """# Gemini CLI Configuration
GEMINI_API_KEY=your-google-gemini-api-key-here

# Text-to-Speech Settings
ENABLE_TTS=true
VOICE_RATE=200
VOICE_VOLUME=0.8

# Response Settings
STREAM_RESPONSES=true
"""
