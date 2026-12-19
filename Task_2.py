
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def explain_status(code):
    messages = {
        200: "Success - Request completed",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource does not exist",
        500: "Internal Server Error - Server problem"
    }

    return messages.get(code, "Unknown status code")


response = requests.get(f"{BASE_URL}/users", timeout=5)

response.raise_for_status()

users = response.json()

print("FIRST 5 USERS")

for user in users[:5]:
    print(f"{user['id']} - {user['name']} - {user['email']}")



post_data = {
    "title": "Python Data Engineering",
    "body": "Learning REST APIs using Python",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=post_data,
    timeout=5
)

print("\nPOST:", response.status_code)
print("Created ID:", response.json()["id"])


put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated Body",
    "userId": 1
}

put_response = requests.put(
    f"{BASE_URL}/posts/1",
    json=put_data,
    timeout=5
)

patch_data = {
    "title": "Partially Updated Title"
}

patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data,
    timeout=5
)


delete_response = requests.delete(
    f"{BASE_URL}/posts/1",
    timeout=5
)

print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)


response = requests.get(
    f"{BASE_URL}/posts/9999",
    timeout=5
)

if response.status_code == 404:
    print("GET /posts/9999 -> 404 Not found")


print("\nSTATUS CODE EXPLANATIONS")

for code in [200, 201, 400, 401, 404, 500]:
    print(code, "-", explain_status(code))
