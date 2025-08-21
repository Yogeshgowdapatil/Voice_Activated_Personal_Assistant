import requests
import json

def get_weather(city="New York"):
    """
    Get weather information for a specified city
    Note: This is a simplified version. For production, you'd want to use a real weather API
    like OpenWeatherMap, WeatherAPI, etc.
    """
    try:
        # This is a mock weather function since we don't have API keys
        # In a real implementation, you would:
        # 1. Sign up for a weather API (like OpenWeatherMap)
        # 2. Get an API key
        # 3. Make HTTP requests to get real weather data
        
        weather_responses = {
            "new york": "The weather in New York is currently 72 degrees Fahrenheit with partly cloudy skies.",
            "london": "The weather in London is currently 15 degrees Celsius with light rain.",
            "tokyo": "The weather in Tokyo is currently 25 degrees Celsius with clear skies.",
            "paris": "The weather in Paris is currently 18 degrees Celsius with overcast conditions.",
            "sydney": "The weather in Sydney is currently 22 degrees Celsius with sunny skies.",
            "mumbai": "The weather in Mumbai is currently 30 degrees Celsius with high humidity.",
            "delhi": "The weather in Delhi is currently 28 degrees Celsius with clear skies.",
            "bangalore": "The weather in Bangalore is currently 24 degrees Celsius with pleasant conditions."
        }
        
        city_lower = city.lower()
        if city_lower in weather_responses:
            return weather_responses[city_lower]
        else:
            return f"I don't have current weather information for {city}. You can check online weather services for accurate information."
            
    except Exception as e:
        return "Sorry, I'm having trouble getting weather information right now."

def get_weather_with_api(city, api_key=None):
    """
    Real weather function using OpenWeatherMap API
    To use this function:
    1. Sign up at https://openweathermap.org/api
    2. Get your free API key
    3. Pass it to this function
    """
    if not api_key:
        return "Weather API key not configured. Using demo data instead."
    
    try:
        base_url = "http://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric"  # Use Celsius
        }
        
        response = requests.get(base_url, params=params)
        data = response.json()
        
        if response.status_code == 200:
            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            
            return f"The weather in {city} is currently {temp} degrees Celsius with {description}. Humidity is {humidity}%."
        else:
            return f"Sorry, I couldn't find weather information for {city}."
            
    except Exception as e:
        return "Sorry, I'm having trouble getting weather information right now."
