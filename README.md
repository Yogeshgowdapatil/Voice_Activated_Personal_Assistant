# 🎤 Voice-Activated Personal Assistant

A fully functional Python-based voice assistant that can understand voice commands and perform various tasks including Wikipedia searches, weather updates, joke telling, YouTube playback, and more!

## ✨ Features

- 🎯 **Speech Recognition** - Understands voice commands using Google Speech Recognition
- 🗣️ **Text-to-Speech** - Responds with natural voice using pyttsx3
- 🔍 **Wikipedia Search** - Get information on any topic
- 🌤️ **Weather Updates** - Get weather information for different cities
- 😂 **Joke Telling** - Tells random jokes, programming jokes, and dad jokes
- 🎵 **YouTube Integration** - Play videos/music on YouTube
- 🌐 **Google Search** - Perform web searches
- ⏰ **Time & Date** - Get current time and date
- ❓ **Help System** - Get list of available commands

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Run the Voice Assistant
```bash
python3 main.py
```

### 3. Start Speaking!
Once the assistant starts, say "Hello Assistant" and begin giving voice commands.

## 🎯 Voice Commands

| Command Example | Action |
|---|---|
| "Hello Assistant" | Greet the assistant |
| "Tell me a joke" | Get a random joke |
| "What time is it?" | Get current time |
| "What's the date?" | Get current date |
| "Weather in New York" | Get weather info |
| "Search for Python programming" | Wikipedia search |
| "Play music on YouTube" | Play video on YouTube |
| "Google artificial intelligence" | Google search |
| "Help" | See all available commands |
| "Goodbye" / "Exit" / "Quit" | Stop the assistant |

## 📁 Project Structure

```
Voice-Activated Personal Assistant/
├── main.py              # Main voice assistant program
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── modules/            # Custom modules
│   ├── __init__.py     # Package initializer
│   ├── weather.py      # Weather functionality
│   └── jokes.py        # Jokes functionality
└── assets/             # Asset files (empty)
```

## 🛠️ Requirements

- **Python 3.7+**
- **Microphone** - For voice input
- **Internet connection** - For speech recognition and web features
- **Speakers/Headphones** - For voice output

## 📦 Dependencies

- `speechrecognition` - Voice input processing
- `pyttsx3` - Text-to-speech conversion
- `wikipedia` - Wikipedia API access
- `pywhatkit` - YouTube and web automation
- `requests` - HTTP requests
- `pyautogui` - GUI automation
- Various system-specific dependencies

## 🔧 Customization

### Adding New Features
1. Create a new module in the `modules/` directory
2. Import it in `main.py`
3. Add command processing logic in `process_command()` method

### Weather API Integration
The weather module currently uses demo data. To use real weather data:
1. Sign up for a free API key at [OpenWeatherMap](https://openweathermap.org/api)
2. Use the `get_weather_with_api()` function in `modules/weather.py`

## 🐛 Troubleshooting

### Common Issues

**"No module named 'speech_recognition'"**
- Run: `pip3 install -r requirements.txt`

**"Microphone not working"**
- Check microphone permissions
- Test microphone with other apps
- Try running with administrator/sudo privileges

**"Speech recognition not working"**
- Check internet connection
- Ensure microphone is not muted
- Speak clearly and close to microphone

**"pyttsx3 not speaking"**
- Check system audio settings
- Try different TTS voices
- On macOS, ensure accessibility permissions are granted

## 🤝 Contributing

Feel free to fork this project and add new features! Some ideas:
- Email integration
- Calendar management
- Smart home control
- News updates
- Music streaming integration
- Language translation

## 📜 License

This project is open source and available under the MIT License.

---

**Enjoy your personal voice assistant! 🎉**
