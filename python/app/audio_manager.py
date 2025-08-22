import os
import subprocess
import shutil
import time
from pathlib import Path
from app.tts_manager import TTSManager

# FIXED: Ensure environment variables are loaded at module level
from dotenv import load_dotenv
load_dotenv()

class AudioManager:
    _instance = None
    _initialized = False
    
    def __new__(cls):
        """Singleton pattern to prevent multiple instances"""
        if cls._instance is None:
            cls._instance = super(AudioManager, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        # Prevent re-initialization if already initialized
        if AudioManager._initialized:
            return
        
        print("🎵 Initializing AudioManager (singleton)")
        
        # FIXED: Debug environment loading
        print(f"🔧 DEBUG: AUDIO_BASE_URL from env = {os.getenv('AUDIO_BASE_URL')}")
        print(f"🔧 DEBUG: NGROK_URL from env = {os.getenv('NGROK_URL')}")
        
        self.base_path = os.path.join(os.getcwd(), 'audio_files')
        
        # FIXED: Proper environment variable handling with current ngrok URL
        audio_base_url = os.getenv('AUDIO_BASE_URL')
        ngrok_url = os.getenv('NGROK_URL')
        
        if audio_base_url:
            self.base_url = audio_base_url
            print(f"✅ Using AUDIO_BASE_URL: {self.base_url}")
        elif ngrok_url:
            self.base_url = f"{ngrok_url}/audio_files"
            print(f"✅ Using NGROK_URL: {self.base_url}")
        else:
            self.base_url = "http://localhost:8005/audio_files"
            print(f"⚠️ Using fallback URL: {self.base_url}")
        
        self.tts_manager = TTSManager()
        
        # 🆕 NEW: Asterisk configuration
        self.use_asterisk = os.getenv('USE_ASTERISK', 'false').lower() == 'true'
        self.asterisk_sounds_path = os.getenv('ASTERISK_SOUNDS_PATH', '/usr/local/var/lib/asterisk/sounds/dishtv')
        self.asterisk_recordings_path = os.getenv('ASTERISK_RECORDINGS_PATH', '/usr/local/var/spool/asterisk/recordings')
        
        # All supported audio categories
        self.audio_categories = [
            'main_flow',        # Core conversation flow
            'specialized',      # Intent-specific responses  
            'confirmations',    # Closing responses
            'utilities',        # Support sounds (expanded)
            'variations',       # Shorter versions for repeats
            'escalation',       # Final conclusion responses
            'temp'             # Generated TTS files
        ]
        
        # Create all necessary directories (only once)
        self._ensure_directories_exist()
        
        # 🆕 NEW: Create Asterisk directories if using Asterisk
        if self.use_asterisk:
            self._ensure_asterisk_directories()
        
        # Build audio file registry for quick lookup
        self.audio_registry = self._build_audio_registry()
        
        # Mark as initialized
        AudioManager._initialized = True
        print(f"✅ AudioManager singleton initialized - Mode: {'Asterisk' if self.use_asterisk else 'HTTP'}")
        print(f"🌐 Base URL set to: {self.base_url}")
    
    def _ensure_directories_exist(self):
        """Ensure all audio directories exist - optimized version"""
        created_dirs = []
        for category in self.audio_categories:
            category_path = os.path.join(self.base_path, category)
            if not os.path.exists(category_path):
                os.makedirs(category_path, exist_ok=True)
                created_dirs.append(category)
        
        if created_dirs:
            print(f"📁 Created directories: {', '.join(created_dirs)}")
        else:
            print("📁 All directories already exist")
    
    def _ensure_asterisk_directories(self):
        """🆕 NEW: Create Asterisk audio directories"""
        try:
            # Create main Asterisk sounds directory
            Path(self.asterisk_sounds_path).mkdir(parents=True, exist_ok=True)
            
            # Create category subdirectories
            for category in self.audio_categories:
                if category != 'temp':
                    category_path = Path(self.asterisk_sounds_path) / category
                    category_path.mkdir(parents=True, exist_ok=True)
            
            # Create recordings directory
            Path(self.asterisk_recordings_path).mkdir(parents=True, exist_ok=True)
            
            print(f"📁 Asterisk directories created: {self.asterisk_sounds_path}")
            
        except Exception as e:
            print(f"⚠️ Could not create Asterisk directories: {str(e)}")
    
    def _build_audio_registry(self):
        """Build registry of all available audio files for fast lookup - optimized"""
        registry = {}
        total_files = 0
        
        for category in self.audio_categories:
            if category == 'temp':
                continue  # Skip temp directory in registry
                
            category_path = os.path.join(self.base_path, category)
            if os.path.exists(category_path):
                registry[category] = {}
                category_files = 0
                
                # Scan for audio files
                try:
                    for file in os.listdir(category_path):
                        if file.endswith(('.mp3', '.wav')):
                            # Store both with and without extension for flexible lookup
                            base_name = os.path.splitext(file)[0]
                            registry[category][base_name] = file
                            registry[category][file] = file
                            category_files += 1
                    
                    total_files += category_files
                    if category_files > 0:
                        print(f"📂 {category}: {category_files} files indexed")
                        
                except Exception as e:
                    print(f"⚠️ Error scanning {category}: {str(e)}")
        
        print(f"📋 Audio registry built: {total_files} files total")
        return registry
    
    def get_audio_url(self, category, filename):
        """Enhanced audio file URL getter with registry lookup - optimized"""
        
        # FIXED: Debug URL generation
        print(f"🔧 DEBUG: Generating URL with base_url = {self.base_url}")
        
        # Quick registry lookup first
        if category in self.audio_registry:
            if filename in self.audio_registry[category]:
                actual_filename = self.audio_registry[category][filename]
                file_path = os.path.join(self.base_path, category, actual_filename)
                if os.path.exists(file_path):
                    url = f"{self.base_url}/{category}/{actual_filename}"
                    print(f"✅ Registry hit: Generated URL = {url}")
                    return url
        
        # Fallback: File system check (should be rare now)
        for ext in ['.mp3', '.wav']:
            if not filename.endswith(ext):
                test_filename = filename + ext
            else:
                test_filename = filename
            
            file_path = os.path.join(self.base_path, category, test_filename)
            if os.path.exists(file_path):
                url = f"{self.base_url}/{category}/{test_filename}"
                print(f"📂 Fallback found: {category}/{test_filename}")
                print(f"✅ Fallback URL: {url}")
                
                # Add to registry for future lookups
                if category not in self.audio_registry:
                    self.audio_registry[category] = {}
                
                base_name = os.path.splitext(test_filename)[0]
                self.audio_registry[category][base_name] = test_filename
                self.audio_registry[category][test_filename] = test_filename
                
                return url
        
        print(f"❌ Audio file not found: {filename} in {category}")
        return None
    
    def convert_mp3_to_asterisk_wav(self, mp3_file_path):
        """🆕 NEW: Convert MP3 to Asterisk-compatible WAV format"""
        try:
            input_path = Path(mp3_file_path)
            
            # Calculate output path in Asterisk sounds directory
            relative_path = input_path.relative_to(self.base_path)
            output_path = Path(self.asterisk_sounds_path) / relative_path.with_suffix('.wav')
            
            # Create output directory if needed
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Check if conversion already done
            if output_path.exists():
                return str(output_path)
            
            # Convert using ffmpeg (8kHz, mono, μ-law for telephony)
            cmd = [
                'ffmpeg', '-i', str(input_path),
                '-ar', '8000',          # 8kHz sample rate
                '-ac', '1',             # Mono channel
                '-acodec', 'pcm_mulaw', # μ-law encoding
                '-f', 'wav',            # WAV format
                '-y',                   # Overwrite output
                str(output_path)
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                print(f"✅ Converted for Asterisk: {output_path.name}")
                return str(output_path)
            else:
                print(f"❌ Conversion failed: {result.stderr}")
                return None
                
        except subprocess.TimeoutExpired:
            print("⏰ Audio conversion timeout")
            return None
        except FileNotFoundError:
            print("❌ ffmpeg not found. Install with: brew install ffmpeg")
            return None
        except Exception as e:
            print(f"❌ Conversion error: {str(e)}")
            return None
    
    def get_asterisk_audio_path(self, category, filename):
        """🆕 NEW: Get local file path for Asterisk audio playback"""
        if not self.use_asterisk:
            return None
        
        # Try WAV first (Asterisk preferred)
        for ext in ['.wav', '.mp3']:
            if not filename.endswith(ext):
                test_filename = filename + ext
            else:
                test_filename = filename
            
            file_path = Path(self.asterisk_sounds_path) / category / test_filename
            
            if file_path.exists():
                # Return path without extension (Asterisk convention)
                return str(file_path.with_suffix(''))
        
        # If WAV doesn't exist, try to convert MP3
        mp3_path = Path(self.base_path) / category / f"{filename}.mp3"
        if mp3_path.exists():
            converted_path = self.convert_mp3_to_asterisk_wav(str(mp3_path))
            if converted_path:
                # Return path without extension
                return str(Path(converted_path).with_suffix(''))
        
        print(f"❌ Asterisk audio not found: {category}/{filename}")
        return None
    
    def get_audio_path_or_url(self, category, filename):
        """🆕 NEW: Smart method: returns Asterisk path or HTTP URL based on mode"""
        if self.use_asterisk:
            return self.get_asterisk_audio_path(category, filename)
        else:
            return self.get_audio_url(category, filename)
    
    def convert_all_audio_for_asterisk(self):
        """🆕 NEW: Convert all MP3 files to Asterisk format - one-time setup"""
        if not self.use_asterisk:
            print("⚠️ Asterisk mode not enabled")
            return
        
        print("🔄 Converting all audio files for Asterisk...")
        converted = 0
        skipped = 0
        failed = 0
        
        for category in self.audio_categories:
            if category == 'temp':
                continue
                
            category_path = Path(self.base_path) / category
            if not category_path.exists():
                continue
            
            for mp3_file in category_path.glob('*.mp3'):
                result = self.convert_mp3_to_asterisk_wav(str(mp3_file))
                if result:
                    converted += 1
                else:
                    failed += 1
        
        print(f"✅ Audio conversion complete: {converted} converted, {failed} failed")
        return {'converted': converted, 'failed': failed}
    
    def validate_asterisk_audio(self):
        """🆕 NEW: Validate Asterisk audio setup"""
        if not self.use_asterisk:
            return {'status': 'disabled'}
        
        validation = {
            'asterisk_sounds_path': os.path.exists(self.asterisk_sounds_path),
            'asterisk_recordings_path': os.path.exists(self.asterisk_recordings_path),
            'converted_files': {},
            'missing_conversions': []
        }
        
        # Check each category
        for category in self.audio_categories:
            if category == 'temp':
                continue
                
            category_stats = {'mp3_count': 0, 'wav_count': 0}
            
            # Count MP3 files
            mp3_path = Path(self.base_path) / category
            if mp3_path.exists():
                category_stats['mp3_count'] = len(list(mp3_path.glob('*.mp3')))
            
            # Count converted WAV files
            wav_path = Path(self.asterisk_sounds_path) / category
            if wav_path.exists():
                category_stats['wav_count'] = len(list(wav_path.glob('*.wav')))
            
            validation['converted_files'][category] = category_stats
            
            # Check for missing conversions
            if category_stats['mp3_count'] > category_stats['wav_count']:
                missing = category_stats['mp3_count'] - category_stats['wav_count']
                validation['missing_conversions'].append(f"{category}: {missing} files")
        
        validation['status'] = 'ready' if not validation['missing_conversions'] else 'needs_conversion'
        
        return validation
    
    def save_recording_for_stt(self, call_id, audio_data, format='wav'):
        """🆕 NEW: Save recorded audio for OpenAI STT processing"""
        try:
            timestamp = int(time.time())
            filename = f"call_{call_id}_{timestamp}.{format}"
            file_path = Path(self.asterisk_recordings_path) / filename
            
            # Save audio data
            with open(file_path, 'wb') as f:
                f.write(audio_data)
            
            print(f"💾 Recording saved: {filename}")
            return str(file_path)
            
        except Exception as e:
            print(f"❌ Failed to save recording: {str(e)}")
            return None
    
    def cleanup_old_recordings(self, max_age_hours=24):
        """🆕 NEW: Clean up old recording files"""
        try:
            recordings_path = Path(self.asterisk_recordings_path)
            if not recordings_path.exists():
                return
            
            current_time = time.time()
            max_age_seconds = max_age_hours * 3600
            
            deleted = 0
            for file_path in recordings_path.glob('call_*.wav'):
                file_age = current_time - file_path.stat().st_mtime
                if file_age > max_age_seconds:
                    file_path.unlink()
                    deleted += 1
            
            if deleted > 0:
                print(f"🗑️ Cleaned up {deleted} old recordings")
                
        except Exception as e:
            print(f"⚠️ Cleanup error: {str(e)}")
    
    def get_audio_with_tts_fallback(self, category, filename, fallback_text):
        """Get audio URL with TTS fallback for missing files"""
        # Try to get existing audio file first
        if self.use_asterisk:
            audio_path = self.get_asterisk_audio_path(category, filename)
            if audio_path:
                return audio_path, 'file'
        else:
            audio_url = self.get_audio_url(category, filename)
            if audio_url:
                return audio_url, 'file'
        
        # If audio file not found, generate using TTS
        print(f"🎵 Generating TTS for: {fallback_text[:50]}...")
        tts_filename = f"{category}_{filename}_{hash(fallback_text) % 10000}"
        
        if self.use_asterisk:
            # For Asterisk, save TTS as WAV file
            tts_path = self.tts_manager.generate_audio_for_asterisk(fallback_text, tts_filename)
            if tts_path:
                return tts_path, 'tts'
        else:
            # For HTTP, generate as usual
            tts_url = self.tts_manager.generate_audio(fallback_text, tts_filename)
            if tts_url:
                return tts_url, 'tts'
        
        return None, 'failed'
    
    def get_variation_audio(self, original_intent, variation_type="short"):
        """Get variation audio for repeated intents"""
        
        variation_mappings = {
            'renovation': f'renovation_{variation_type}',
            'ost': f'ost_{variation_type}', 
            'money_issue': f'money_issue_{variation_type}',
            'delay_request': f'delay_request_{variation_type}'
        }
        
        if original_intent in variation_mappings:
            variation_filename = variation_mappings[original_intent]
            return self.get_audio_path_or_url('variations', variation_filename)
        
        return None
    
    def get_utility_audio(self, utility_type):
        """Get utility audio (acknowledgments, clarifications, etc.)"""
        
        utility_mappings = {
            'clarification': 'clarification',
            'understanding': 'understanding', 
            'acknowledgment': 'acknowledgment_short',
            'patience': 'patience',
            'final_warning': 'final_warning',
            'thank_you': 'thank_you'
        }
        
        if utility_type in utility_mappings:
            filename = utility_mappings[utility_type]
            return self.get_audio_path_or_url('utilities', filename)
        
        return None
    
    def get_escalation_audio(self, escalation_type):
        """Get escalation audio for conversation conclusion"""
        
        escalation_mappings = {
            'professional_end': 'professional_end',
            'final_conclusion': 'final_conclusion',
            'urgent_final': 'urgent_final'
        }
        
        if escalation_type in escalation_mappings:
            filename = escalation_mappings[escalation_type]
            return self.get_audio_path_or_url('escalation', filename)
        
        return None
    
    def list_audio_files(self):
        """Enhanced audio file listing with all categories"""
        audio_files = {}
        
        for category in self.audio_categories:
            category_path = os.path.join(self.base_path, category)
            if os.path.exists(category_path):
                files = [f for f in os.listdir(category_path) if f.endswith(('.wav', '.mp3'))]
                audio_files[category] = {
                    'count': len(files),
                    'files': files,
                    'path': category_path
                }
        
        return audio_files
    
    def get_audio_stats(self):
        """Get comprehensive audio statistics"""
        stats = {
            'mode': 'asterisk' if self.use_asterisk else 'http',
            'total_categories': len(self.audio_categories),
            'categories': {},
            'total_files': 0,
            'total_size_mb': 0,
            'registry_efficiency': 0,
            'asterisk_status': None
        }
        
        registry_files = sum(len(cat) // 2 for cat in self.audio_registry.values())  # Divide by 2 because each file stored twice
        
        for category in self.audio_categories:
            category_path = os.path.join(self.base_path, category)
            if os.path.exists(category_path):
                files = [f for f in os.listdir(category_path) if f.endswith(('.wav', '.mp3'))]
                
                # Calculate total size
                category_size = 0
                for file in files:
                    file_path = os.path.join(category_path, file)
                    try:
                        category_size += os.path.getsize(file_path)
                    except:
                        pass
                
                stats['categories'][category] = {
                    'file_count': len(files),
                    'size_mb': round(category_size / (1024 * 1024), 2),
                    'files': files,
                    'in_registry': category in self.audio_registry
                }
                
                stats['total_files'] += len(files)
                stats['total_size_mb'] += category_size
        
        stats['total_size_mb'] = round(stats['total_size_mb'] / (1024 * 1024), 2)
        stats['registry_efficiency'] = round((registry_files / max(stats['total_files'], 1)) * 100, 1)
        
        # Add Asterisk status if enabled
        if self.use_asterisk:
            stats['asterisk_status'] = self.validate_asterisk_audio()
        
        return stats
    
    # FIXED: Add education-specific method that main.py is calling
    def get_education_audio_stats(self):
        """Get education-specific audio statistics (called by main.py health check)"""
        return self.get_audio_stats()
    
    def validate_audio_setup(self):
        """Validate complete audio setup"""
        
        validation_results = {
            'mode': 'asterisk' if self.use_asterisk else 'http',
            'directories': {},
            'critical_files': {},
            'recommendations': [],
            'status': 'unknown',
            'singleton_status': 'active' if AudioManager._initialized else 'not_initialized',
            'asterisk_validation': None
        }
        
        # Check directories
        for category in self.audio_categories:
            category_path = os.path.join(self.base_path, category)
            validation_results['directories'][category] = os.path.exists(category_path)
        
        # Check critical files
        critical_files = {
            'main_flow': ['opening', 'timeline_confirmation', 'standard_urgency', 'online_payment_offer'],
            'specialized': ['ost_flow', 'tv_problem', 'competition', 'money_issue', 'renovation'],
            'confirmations': ['positive_confirmation', 'ultimate_attempt', 'professional_closure'],
            'utilities': ['clarification', 'acknowledgment_short', 'final_warning'],
            'variations': ['renovation_short', 'ost_brief', 'money_issue_quick', 'delay_request_brief'],
            'escalation': ['professional_end', 'final_conclusion', 'urgent_final']
        }
        
        for category, files in critical_files.items():
            validation_results['critical_files'][category] = {}
            for file in files:
                if self.use_asterisk:
                    path = self.get_asterisk_audio_path(category, file)
                    validation_results['critical_files'][category][file] = path is not None
                else:
                    url = self.get_audio_url(category, file)
                    validation_results['critical_files'][category][file] = url is not None
        
        # Generate recommendations
        missing_dirs = [cat for cat, exists in validation_results['directories'].items() if not exists]
        if missing_dirs:
            validation_results['recommendations'].append(f"Create missing directories: {', '.join(missing_dirs)}")
        
        missing_files = []
        for category, files in validation_results['critical_files'].items():
            for file, exists in files.items():
                if not exists:
                    missing_files.append(f"{category}/{file}")
        
        if missing_files:
            validation_results['recommendations'].append(f"Record missing audio files: {', '.join(missing_files[:5])}")
            if len(missing_files) > 5:
                validation_results['recommendations'].append(f"... and {len(missing_files) - 5} more files")
        
        # Asterisk-specific validation
        if self.use_asterisk:
            validation_results['asterisk_validation'] = self.validate_asterisk_audio()
            if validation_results['asterisk_validation']['status'] == 'needs_conversion':
                validation_results['recommendations'].append("Run convert_all_audio_for_asterisk() to convert MP3 files")
        
        # Determine overall status
        total_critical = sum(len(files) for files in critical_files.values())
        existing_critical = sum(
            sum(1 for exists in files.values() if exists) 
            for files in validation_results['critical_files'].values()
        )
        
        coverage_percent = (existing_critical / total_critical) * 100
        
        if coverage_percent >= 95:
            validation_results['status'] = 'excellent'
        elif coverage_percent >= 80:
            validation_results['status'] = 'good'
        elif coverage_percent >= 60:
            validation_results['status'] = 'fair'
        else:
            validation_results['status'] = 'poor'
        
        validation_results['coverage_percent'] = round(coverage_percent, 1)
        
        return validation_results
    
    def refresh_registry(self):
        """Refresh audio registry after new files are added"""
        print("🔄 Refreshing audio registry...")
        self.audio_registry = self._build_audio_registry()
        print("✅ Audio registry refreshed")
        
    def get_random_audio(self, category):
        """Get random audio file from category (useful for testing)"""
        if category in self.audio_registry and self.audio_registry[category]:
            import random
            # Get only base names (without extensions)
            base_names = [k for k in self.audio_registry[category].keys() if not k.endswith(('.mp3', '.wav'))]
            if base_names:
                filename = random.choice(base_names)
                return self.get_audio_path_or_url(category, filename)
        return None
    
    @classmethod
    def reset_singleton(cls):
        """Reset singleton for testing purposes"""
        cls._instance = None
        cls._initialized = False
        print("🔄 AudioManager singleton reset")
    
    def get_registry_status(self):
        """Get detailed registry status for debugging"""
        return {
            'mode': 'asterisk' if self.use_asterisk else 'http',
            'singleton_active': AudioManager._initialized,
            'instance_id': id(self),
            'categories_in_registry': list(self.audio_registry.keys()),
            'total_entries': sum(len(cat) for cat in self.audio_registry.values()),
            'base_path': self.base_path,
            'base_url': self.base_url,
            'asterisk_sounds_path': self.asterisk_sounds_path if self.use_asterisk else None,
            'asterisk_recordings_path': self.asterisk_recordings_path if self.use_asterisk else None
        }