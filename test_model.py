#!/usr/bin/env python3
"""
Quick test script to verify the model name fix.
"""
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def test_model_availability():
    """Test if the gemini-1.5-flash model is available."""
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ GEMINI_API_KEY not set. Please set your API key first.")
        return False
    
    try:
        genai.configure(api_key=api_key)
        
        # List available models
        models = genai.list_models()
        print("📋 Available models:")
        for model in models:
            if 'gemini' in model.name.lower():
                print(f"  - {model.name}")
        
        # Test the specific model
        print("\n🧪 Testing gemini-1.5-flash model...")
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Try a simple request
        response = model.generate_content("Say 'Hello from Gemini!' in one word.")
        print(f"✅ Model works! Response: {response.text}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_model_availability()
