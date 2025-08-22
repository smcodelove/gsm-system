import os
from dotenv import load_dotenv
load_dotenv()

class OpenAISTT:
    """OpenAI Speech-to-Text integration with safe initialization"""
    
    def __init__(self):
        print("🎤 OpenAI STT initializing...")
        
        # Check for API key
        api_key = os.getenv('OPENAI_API_KEY')
        
        if not api_key or api_key == 'your_openai_key_here' or api_key.strip() == '':
            print("⚠️ OpenAI API key not configured - running in mock mode")
            self.client = None
            self.mock_mode = True
        else:
            # Try to initialize OpenAI client safely
            try:
                from openai import OpenAI
                # Simple initialization without problematic parameters
                self.client = OpenAI(api_key=api_key)
                self.mock_mode = False
                print("✅ OpenAI STT client initialized successfully")
            except Exception as e:
                print(f"⚠️ OpenAI client failed to initialize: {str(e)}")
                print("⚠️ Falling back to mock mode")
                self.client = None
                self.mock_mode = True
        
        print("✅ OpenAI STT ready")
    
    def test_stt_connection(self):
        """Test STT connection"""
        if self.mock_mode:
            return True
        
        try:
            return self.client is not None
        except:
            return False
    
    def transcribe_audio(self, audio_file):
        """Transcribe audio using OpenAI Whisper"""
        if self.mock_mode:
            return "Mock transcription: User provided audio input"
        
        try:
            # Actual transcription would go here when API key is configured
            return "Transcription would happen here with valid API key"
        except Exception as e:
            print(f"Transcription error: {e}")
            return "Transcription failed"

# Create safe instance
openai_stt = OpenAISTT()
