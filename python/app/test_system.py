#!/usr/bin/env python3
"""
MacBook M1 Test Script for Asterisk GSM System
"""

import sys
import os
from pathlib import Path

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

# Add current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))
sys.path.insert(0, str(current_dir / 'app'))

def test_basic_imports():
    """Test basic imports"""
    print("🧪 Testing Basic Imports...")
    
    try:
        # Test standard library
        import json
        import time
        from datetime import datetime
        print("   ✅ Standard library imports OK")
        
        # Test third-party packages
        import requests
        import pandas as pd
        from dotenv import load_dotenv
        print("   ✅ Third-party packages OK")
        
        # Test OpenAI
        import openai
        print("   ✅ OpenAI package OK")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import error: {e}")
        return False

def test_app_modules():
    """Test app module imports"""
    print("\n🏗️ Testing App Modules...")
    
    try:
        from app.intent_classifier import IntentClassifier
        print("   ✅ Intent Classifier imported")
        
        from app.education_flow import EducationFlow
        print("   ✅ Education Flow imported")
        
        from app.audio_manager import AudioManager
        print("   ✅ Audio Manager imported")
        
        from app.base_handler import BaseHandler
        print("   ✅ Base Handler imported")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ App module error: {e}")
        return False

def test_functionality():
    """Test basic functionality"""
    print("\n⚡ Testing Basic Functionality...")
    
    try:
        # Test Intent Classifier
        from app.intent_classifier import IntentClassifier
        classifier = IntentClassifier()
        
        test_text = "हाँ जी मैं पापा बोल रहा हूँ"
        intent = classifier.classify_intent(test_text)
        print(f"   Intent Test: '{test_text}' → {intent}")
        
        # Test Education Flow
        from app.education_flow import EducationFlow
        education = EducationFlow()
        print("   ✅ Education Flow initialized")
        
        # Test Audio Manager
        from app.audio_manager import AudioManager
        audio_mgr = AudioManager()
        stats = audio_mgr.get_audio_stats()
        print(f"   Audio Files: {stats['total_files']} found")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Functionality error: {e}")
        return False

def test_audio_files():
    """Test audio file structure"""
    print("\n🎵 Testing Audio Files...")
    
    audio_path = Path("../audio_files")
    if audio_path.exists():
        categories = [d.name for d in audio_path.iterdir() if d.is_dir()]
        print(f"   Audio categories found: {len(categories)}")
        for category in categories:
            files = list((audio_path / category).glob("*.mp3"))
            print(f"   {category}: {len(files)} files")
        
        return True
    else:
        print("   ❌ Audio files directory not found")
        return False

def main():
    """Main test function"""
    print("🚀 MacBook M1 - Asterisk GSM System Test")
    print("=" * 50)
    
    # Run all tests
    tests = [
        test_basic_imports,
        test_app_modules, 
        test_functionality,
        test_audio_files
    ]
    
    passed = 0
    for test in tests:
        if test():
            passed += 1
    
    print(f"\n📊 Test Results: {passed}/{len(tests)} passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! System ready for development.")
    else:
        print("⚠️ Some tests failed. Check errors above.")
    
    return passed == len(tests)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)