"""
Google Gemini API client for terminal interactions.
"""
import os
import google.generativeai as genai
from typing import Optional, Generator
import logging

logger = logging.getLogger(__name__)

class GeminiClient:
    """Client for interacting with Google Gemini API."""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Gemini client.
        
        Args:
            api_key: Google Gemini API key. If None, will try to load from environment.
        """
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        if not self.api_key:
            raise ValueError(
                "API key required. Set GEMINI_API_KEY environment variable or pass api_key parameter."
            )
        
        genai.configure(api_key=self.api_key)
        
        # Initialize the model (using gemini-1.5-flash for free tier)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Start a chat session for conversation continuity
        self.chat_session = None
        self.reset_chat()
    
    def reset_chat(self):
        """Reset the chat session to start fresh conversation."""
        self.chat_session = self.model.start_chat(history=[])
        logger.info("Chat session reset")
    
    def send_message(self, message: str, stream: bool = False) -> str:
        """
        Send a message to Gemini and get a response.
        
        Args:
            message: The user's message
            stream: Whether to stream the response
            
        Returns:
            The AI's response as a string
        """
        try:
            if stream:
                response = self.chat_session.send_message(message, stream=True)
                return self._handle_streaming_response(response)
            else:
                response = self.chat_session.send_message(message)
                return response.text
        except Exception as e:
            logger.error(f"Error sending message: {e}")
            raise
    
    def _handle_streaming_response(self, response_stream) -> str:
        """
        Handle streaming response from Gemini.
        
        Args:
            response_stream: The streaming response object
            
        Returns:
            The complete response as a string
        """
        full_response = ""
        try:
            for chunk in response_stream:
                if chunk.text:
                    full_response += chunk.text
                    print(chunk.text, end='', flush=True)
            print()  # New line after streaming
            return full_response
        except Exception as e:
            logger.error(f"Error handling streaming response: {e}")
            raise
    
    def get_chat_history(self) -> list:
        """Get the current chat history."""
        return self.chat_session.history if self.chat_session else []
    
    def clear_history(self):
        """Clear the chat history."""
        self.reset_chat()
        logger.info("Chat history cleared")
