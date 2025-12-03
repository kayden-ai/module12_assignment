import requests

def get_weather(municipality):
    api_key = "YOUR_API_KEY"
    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": municipality,
        "appid": api_key
    }

    try:
        response = requests.get(base_url, params=params)

        if response.status_code == 401:
            print("Error: Invalid API key. Please check your configuration.")
            return
        elif response.status_code == 404:
            print("Error: Municipality not found.")
            return
        response.raise_for_status()
        data = response.json()

        weather_desc = data["weather"][0]["description"]

        temp_kelvin = data["main"]["temp"]
        temp_celsius = temp_kelvin - 273.15

        print(f"Weather in {municipality}:")
        print(f"Condition: {weather_desc}")
        print(f"Temperature: {temp_celsius:.2f} °C")

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")

city = input("Enter the name of a municipality: ")
get_weather(city)