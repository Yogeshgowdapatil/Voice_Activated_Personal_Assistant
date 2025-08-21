#!/usr/bin/env python3
"""
Force macOS microphone permission request
"""
import subprocess
import time
import sys

def force_microphone_permission():
    print("🎤 Attempting to force macOS microphone permission request...")
    print("📝 This should trigger a permission dialog from macOS")
    print("⏳ Please wait...")
    
    # Try using subprocess to run a command that definitely needs microphone access
    try:
        # This AppleScript should definitely trigger permission request
        script = """
        tell application "Terminal"
            activate
        end tell
        
        delay 1
        
        tell application "System Events"
            try
                set micStatus to (do shell script "python3 -c 'import pyaudio; p = pyaudio.PyAudio(); print(p.get_device_count()); p.terminate()'")
            on error errMsg
                display dialog "Microphone access needed for Voice Assistant" & return & return & "Error: " & errMsg buttons {"OK"} default button "OK"
            end try
        end tell
        """
        
        print("🔄 Running permission request script...")
        result = subprocess.run(['osascript', '-e', script], 
                              capture_output=True, text=True, timeout=15)
        
        print(f"Script completed with code: {result.returncode}")
        if result.stdout:
            print(f"Output: {result.stdout}")
        if result.stderr:
            print(f"Error: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        print("⏰ Script timed out (this is normal)")
    except Exception as e:
        print(f"❌ Error running script: {e}")
    
    print("\n" + "="*60)
    print("🔒 If no permission dialog appeared, manually grant permissions:")
    print("1. Apple Menu → System Preferences → Security & Privacy")
    print("2. Click Privacy tab → Select Microphone")
    print("3. Click the lock icon (🔒) and enter your password")
    print("4. Find 'Terminal' and check the box")
    print("5. If Terminal isn't there, click '+' and add it")
    print("="*60)
    
    # Test if it worked
    print("\n🧪 Testing microphone access after permission attempt...")
    try:
        import pyaudio
        pa = pyaudio.PyAudio()
        device_count = pa.get_device_count()
        pa.terminate()
        
        if device_count > 0:
            print(f"✅ SUCCESS! Found {device_count} audio devices")
            print("🎤 Voice commands should now work!")
            return True
        else:
            print("❌ Still no audio devices found")
            print("🔧 You may need to manually grant permissions")
            return False
            
    except Exception as e:
        print(f"❌ Still can't access microphone: {e}")
        return False

if __name__ == "__main__":
    force_microphone_permission()
