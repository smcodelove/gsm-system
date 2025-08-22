import requests
import os
import tempfile
from typing import Optional

class TTSManager:
    def __init__(self):
        self.api_key = os.getenv('ELEVENLABS_API_KEY')
        self.voice_id = os.getenv('ELEVENLABS_VOICE_ID', 'EXAVITQu4vr4xnSDxMaL')  # Default Hindi female voice
        self.base_url = "https://api.elevenlabs.io/v1"
        
    def generate_audio(self, text: str, filename: str = None) -> Optional[str]:
        """Generate audio using ElevenLabs TTS"""
        if not self.api_key:
            print("ElevenLabs API key not found")
            return None
            
        url = f"{self.base_url}/text-to-speech/{self.voice_id}"
        
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.api_key
        }
        
        data = {
            "text": text,
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75,
                "style": 0.0,
                "use_speaker_boost": True
            }
        }
        
        try:
            response = requests.post(url, json=data, headers=headers)
            
            if response.status_code == 200:
                # Save to temporary file
                if filename:
                    audio_path = os.path.join('audio_files', 'temp', f"{filename}.mp3")
                    os.makedirs(os.path.dirname(audio_path), exist_ok=True)
                else:
                    # Create temporary file
                    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3', dir='audio_files/temp')
                    audio_path = temp_file.name
                    temp_file.close()
                
                with open(audio_path, 'wb') as f:
                    f.write(response.content)
                
                # Return relative URL for serving
                relative_path = audio_path.replace('audio_files/', '')
                return f"{os.getenv('AUDIO_BASE_URL', 'http://localhost:8005/audio_files')}/{relative_path}"
                
            else:
                print(f"ElevenLabs API error: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"TTS generation error: {str(e)}")
            return None
    
    def get_available_voices(self):
        """Get list of available voices"""
        if not self.api_key:
            return None
            
        url = f"{self.base_url}/voices"
        headers = {"xi-api-key": self.api_key}
        
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Failed to get voices: {response.status_code}")
                return None
        except Exception as e:
            print(f"Error getting voices: {str(e)}")
            return None