"""
Text-to-Speech functionality for the Gemini CLI.
"""
import pyttsx3
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class TextToSpeech:
    """Text-to-speech engine using pyttsx3."""
    
    def __init__(self, rate: int = 200, volume: float = 0.8):
        """
        Initialize the TTS engine.
        
        Args:
            rate: Speech rate (words per minute)
            volume: Volume level (0.0 to 1.0)
        """
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', rate)
            self.engine.setProperty('volume', volume)
            
            # Get available voices
            voices = self.engine.getProperty('voices')
            if voices:
                # Try to find a more natural sounding voice
                for voice in voices:
                    if 'english' in voice.name.lower() or 'en' in voice.id.lower():
                        self.engine.setProperty('voice', voice.id)
                        break
            
            logger.info(f"TTS initialized with rate={rate}, volume={volume}")
            
        except Exception as e:
            logger.error(f"Failed to initialize TTS engine: {e}")
            self.engine = None
    
    def speak(self, text: str) -> bool:
        """
        Convert text to speech.
        
        Args:
            text: The text to speak
            
        Returns:
            True if successful, False otherwise
        """
        if not self.engine:
            logger.warning("TTS engine not available")
            return False
        
        try:
            # Clean up the text for better speech
            clean_text = self._clean_text(text)
            
            # Say the text
            self.engine.say(clean_text)
            self.engine.runAndWait()
            return True
            
        except Exception as e:
            logger.error(f"Error during speech: {e}")
            return False
    
    def _clean_text(self, text: str) -> str:
        """
        Clean text for better speech output.
        
        Args:
            text: Raw text
            
        Returns:
            Cleaned text
        """
        # Remove markdown formatting
        import re
        
        # Remove code blocks
        text = re.sub(r'```[\s\S]*?```', '[code block]', text)
        # Remove inline code
        text = re.sub(r'`([^`]+)`', r'\1', text)
        # Remove markdown headers
        text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
        # Remove markdown bold/italic
        text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
        text = re.sub(r'\*([^*]+)\*', r'\1', text)
        
        return text.strip()
    
    def set_rate(self, rate: int):
        """Set the speech rate."""
        if self.engine:
            self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume: float):
        """Set the volume level."""
        if self.engine:
            self.engine.setProperty('volume', volume)
    
    def stop(self):
        """Stop any ongoing speech."""
        if self.engine:
            self.engine.stop()
