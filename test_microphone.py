#!/usr/bin/env python3
"""
Simple microphone test to trigger macOS permission dialog
"""
import speech_recognition as sr
import pyaudio

def test_microphone_permissions():
    print("🎤 Testing microphone access...")
    
    # Test PyAudio device access
    try:
        pa = pyaudio.PyAudio()
        device_count = pa.get_device_count()
        print(f"PyAudio found {device_count} audio devices")
        
        if device_count > 0:
            print("\nAvailable audio devices:")
            for i in range(device_count):
                try:
                    info = pa.get_device_info_by_index(i)
                    if info['maxInputChannels'] > 0:
                        print(f"  Input Device {i}: {info['name']}")
                    if info['maxOutputChannels'] > 0:
                        print(f"  Output Device {i}: {info['name']}")
                except Exception as e:
                    print(f"  Error accessing device {i}: {e}")
        
        pa.terminate()
    except Exception as e:
        print(f"PyAudio error: {e}")
    
    # Test SpeechRecognition microphone access
    print("\n🎧 Testing SpeechRecognition microphone access...")
    try:
        r = sr.Recognizer()
        mic = sr.Microphone()
        
        with mic as source:
            print("✅ Microphone access successful!")
            print("🔊 Say something (you have 3 seconds)...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=3)
            
        print("🔄 Processing speech...")
        text = r.recognize_google(audio)
        print(f"👤 You said: '{text}'")
        
    except sr.WaitTimeoutError:
        print("⏰ No speech detected within timeout")
    except sr.UnknownValueError:
        print("🤷‍♂️ Could not understand the audio")
    except sr.RequestError as e:
        print(f"🌐 Speech recognition service error: {e}")
    except Exception as e:
        print(f"❌ Microphone access error: {e}")
        print("\n💡 This usually means:")
        print("1. Terminal doesn't have microphone permissions")
        print("2. No microphone is available")
        print("3. Another application is using the microphone")

if __name__ == "__main__":
    test_microphone_permissions()
