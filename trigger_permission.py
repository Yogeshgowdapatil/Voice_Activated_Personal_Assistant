#!/usr/bin/env python3
"""
Script to trigger macOS microphone permission dialog
"""
import subprocess
import sys

def trigger_microphone_permission():
    """
    This script will try multiple methods to trigger the macOS microphone permission dialog
    """
    print("🔐 Attempting to trigger macOS microphone permission dialog...")
    
    # Method 1: Try using AppleScript to request microphone access
    applescript_code = '''
    tell application "System Events"
        try
            do shell script "python3 -c 'import speech_recognition as sr; r = sr.Recognizer(); mic = sr.Microphone(); r.listen(mic, timeout=1)'"
        on error
            display notification "Microphone access requested" with title "Voice Assistant"
        end try
    end tell
    '''
    
    try:
        print("📝 Method 1: Trying AppleScript approach...")
        result = subprocess.run(['osascript', '-e', applescript_code], 
                              capture_output=True, text=True, timeout=10)
        print(f"AppleScript result: {result.returncode}")
    except Exception as e:
        print(f"❌ AppleScript method failed: {e}")
    
    # Method 2: Try direct audio device access
    print("🎤 Method 2: Trying direct audio device access...")
    try:
        import sounddevice as sd
        # This should trigger permission request
        devices = sd.query_devices()
        print(f"Found {len(devices)} devices")
        
        # Try to access default input
        try:
            default_input = sd.default.device[0]
            print(f"Default input device: {default_input}")
        except Exception as e:
            print(f"No default input device: {e}")
            
    except Exception as e:
        print(f"❌ Sounddevice method failed: {e}")
    
    # Method 3: Try PyAudio approach
    print("🎧 Method 3: Trying PyAudio approach...")
    try:
        import pyaudio
        pa = pyaudio.PyAudio()
        device_count = pa.get_device_count()
        print(f"PyAudio found {device_count} devices")
        pa.terminate()
    except Exception as e:
        print(f"❌ PyAudio method failed: {e}")
    
    print("\n" + "="*60)
    print("🔒 IMPORTANT: If no permission dialog appeared, you need to:")
    print("1. Open System Preferences → Security & Privacy → Privacy → Microphone")
    print("2. Click the lock icon to make changes (enter your password)")
    print("3. Make sure 'Terminal' is in the list and checked")
    print("4. If Terminal isn't there, click '+' and add '/Applications/Utilities/Terminal.app'")
    print("5. Restart Terminal and try again")
    print("="*60)

if __name__ == "__main__":
    trigger_microphone_permission()
