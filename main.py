#!/usr/bin/env python3
"""
Voice-Activated Personal Assistant
A Python-based voice assistant that can perform various tasks like:
- Wikipedia searches
- Weather updates
- Jokes
- Time/Date queries
- YouTube searches
- And more!
"""

import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import sys
import os

# Import custom modules
from modules import weather, jokes

class VoiceAssistant:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.use_voice = False  # Flag to track if voice is available
        
        # Try to initialize microphone with better error handling
        try:
            # Debug available microphones
            print("🔍 Checking available audio devices...")
            import pyaudio
            pa = pyaudio.PyAudio()
            device_count = pa.get_device_count()
            print(f"Found {device_count} audio devices")
            
            # List available input devices
            input_devices = []
            for i in range(device_count):
                try:
                    info = pa.get_device_info_by_index(i)
                    if info['maxInputChannels'] > 0:
                        input_devices.append((i, info['name']))
                        print(f"  📱 Input device {i}: {info['name']}")
                except:
                    pass
            
            pa.terminate()
            
            if input_devices:
                # Try to use the first available input device
                device_index = input_devices[0][0]
                print(f"🎤 Attempting to use device {device_index}: {input_devices[0][1]}")
                self.microphone = sr.Microphone(device_index=device_index)
                self.use_voice = True
            else:
                # Try default microphone as fallback
                print("⚠️  No specific input devices found, trying default microphone...")
                self.microphone = sr.Microphone()
                self.use_voice = True
                
        except Exception as e:
            print(f"❌ Microphone initialization error: {e}")
            print("\n🔄 FALLBACK MODE: Switching to text-based input")
            print("📝 You can still use all features by typing commands instead of speaking!")
            print("\n🔧 To enable voice mode later:")
            print("   - Open System Preferences → Security & Privacy → Privacy → Microphone")
            print("   - Ensure Terminal is checked/enabled")
            print("   - Restart Terminal and try again")
            self.microphone = None
            self.use_voice = False
        
        # Configure text-to-speech
        voices = self.engine.getProperty('voices')
        if voices:
            self.engine.setProperty('voice', voices[0].id)  # Use first available voice
        self.engine.setProperty('rate', 150)  # Speech rate
        self.engine.setProperty('volume', 0.9)  # Volume level
        
        # Assistant name
        self.name = "Assistant"
        
        if self.use_voice:
            print(f"🎤 {self.name} is ready! Say 'Hello Assistant' to start.")
        else:
            print(f"📝 {self.name} is ready in TEXT MODE! Type 'hello' to start.")
            print("💡 Try commands like: 'help', 'time', 'tell me a joke', 'search for python programming'")
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"🤖 {self.name}: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice input and convert to text, or get text input as fallback"""
        if self.use_voice and self.microphone:
            try:
                with self.microphone as source:
                    print("🎧 Listening...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                
                print("🔄 Processing...")
                command = self.recognizer.recognize_google(audio)
                print(f"👤 You said: {command}")
                return command.lower()
                
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't understand that. Could you please repeat?")
                return None
            except sr.RequestError:
                self.speak("Sorry, I'm having trouble connecting to the speech service.")
                return None
            except sr.WaitTimeoutError:
                print("⏰ Listening timeout")
                return None
        else:
            # Text input fallback mode
            try:
                print("📝 Text mode - Type your command (or 'exit' to quit):")
                command = input("> ").strip()
                if command:
                    print(f"👤 You typed: {command}")
                    return command.lower()
                return None
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                return "exit"
            except Exception as e:
                print(f"Error reading input: {e}")
                return None
    
    def process_command(self, command):
        """Process voice commands and execute appropriate actions"""
        if not command:
            return
        
        # Greetings
        if any(word in command for word in ['hello', 'hi', 'hey']):
            self.speak(f"Hello! I'm your voice assistant. How can I help you today?")
        
        # Wikipedia search
        elif 'wikipedia' in command or 'search for' in command:
            try:
                query = command.replace('wikipedia', '').replace('search for', '').strip()
                if query:
                    self.speak(f"Searching Wikipedia for {query}")
                    result = wikipedia.summary(query, sentences=2)
                    self.speak(result)
                else:
                    self.speak("What would you like me to search for?")
            except wikipedia.exceptions.DisambiguationError as e:
                self.speak(f"Multiple results found. Being more specific: {e.options[0]}")
                result = wikipedia.summary(e.options[0], sentences=2)
                self.speak(result)
            except wikipedia.exceptions.PageError:
                self.speak("Sorry, I couldn't find information about that topic.")
        
        # Time and date
        elif 'time' in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
        
        elif 'date' in command:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today's date is {current_date}")
        
        # Weather
        elif 'weather' in command:
            city = self.extract_city(command)
            weather_info = weather.get_weather(city)
            self.speak(weather_info)
        
        # Jokes
        elif 'joke' in command:
            joke = jokes.get_random_joke()
            self.speak(joke)
        
        # YouTube
        elif 'play' in command and 'youtube' in command:
            song = command.replace('play', '').replace('on youtube', '').replace('youtube', '').strip()
            if song:
                self.speak(f"Playing {song} on YouTube")
                pywhatkit.playonyt(song)
            else:
                self.speak("What would you like me to play on YouTube?")
        
        # Web search
        elif 'google' in command or 'search' in command:
            query = command.replace('google', '').replace('search', '').strip()
            if query:
                self.speak(f"Searching Google for {query}")
                pywhatkit.search(query)
            else:
                self.speak("What would you like me to search for?")
        
        # System commands
        elif 'exit' in command or 'quit' in command or 'goodbye' in command:
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Help
        elif 'help' in command:
            help_text = """I can help you with:
            - Wikipedia searches: Say 'search for' followed by your topic
            - Weather updates: Say 'weather' followed by city name
            - Tell jokes: Say 'tell me a joke'
            - Play YouTube videos: Say 'play' followed by song name 'on YouTube'
            - Current time: Say 'what time is it'
            - Current date: Say 'what's the date'
            - Google search: Say 'google' followed by your query
            - Exit: Say 'goodbye', 'exit', or 'quit'"""
            self.speak(help_text)
        
        # Unknown command
        else:
            self.speak("I'm not sure how to help with that. Say 'help' to see what I can do.")
        
        return True
    
    def extract_city(self, command):
        """Extract city name from weather command"""
        words = command.split()
        if 'in' in words:
            try:
                city_index = words.index('in') + 1
                if city_index < len(words):
                    return words[city_index]
            except ValueError:
                pass
        return "your location"  # Default
    
    def run(self):
        """Main loop for the voice assistant"""
        self.speak(f"Hello! I'm your voice assistant. Say 'help' to see what I can do.")
        
        while True:
            try:
                command = self.listen()
                if command:
                    should_continue = self.process_command(command)
                    if not should_continue:
                        break
            except KeyboardInterrupt:
                self.speak("Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                self.speak("Sorry, I encountered an error. Please try again.")

def main():
    """Main function to start the voice assistant"""
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except Exception as e:
        print(f"Failed to start voice assistant: {e}")
        print("Make sure you have a microphone connected and the required packages installed.")

if __name__ == "__main__":
    main()