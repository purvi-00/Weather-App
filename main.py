import requests

print("===== WEATHER APP =====")

city = input("Enter city name: ")

# API Key (Get from OpenWeather website)
API_KEY = "YOUR_NEW_API_KEY_HERE"  # Replace with your actual API key
api_key = API_KEY

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

# Check if the request was successful
if response.status_code != 200:
    print(f"Error: API request failed with status code {response.status_code}")
    try:
        error_data = response.json()
        print(f"Error message: {error_data.get('message', 'No error message provided')}")
    except:
        print(f"Response text: {response.text}")
    exit()

data = response.json()

# Check if city exists and API call was successful
if data.get("cod") == 200:
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["description"]

    print(f"\nWeather in {city}")
    print(f"Temperature: {temperature}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {weather}")

elif data.get("cod") == "404":
    print("City not found.")
else:
    print(f"API Error: {data.get('message', 'Unknown error')}")
    print(f"Error code: {data.get('cod', 'Unknown')}")