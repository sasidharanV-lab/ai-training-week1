
import requests
import os
import json

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


try:
    response = requests.get(
        "https://httpbin.org/headers",
        headers={"X-API-Key": API_KEY},
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    received_key = data["headers"].get("X-Api-Key")

    print("Server received key:", received_key)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")



try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")


# 4. Parse nested JSON using .get()

nested_json = {
    "status": "success",
    "data": {
        "user": {
            "id": 101,
            "name": "John",
            "email": "john@example.com"
        },
        "location": {
            "city": "Chennai",
            "country": "India"
        }
    }
}

data = nested_json.get("data", {})

user = data.get("user", {})
location = data.get("location", {})

result = {
    "id": user.get("id"),
    "name": user.get("name"),
    "email": user.get("email"),
    "city": location.get("city"),
    "country": location.get("country")
}

with open("result.json", "w") as file:
    json.dump(result, file, indent=4)

print("\nJSON data saved successfully to result.json")
