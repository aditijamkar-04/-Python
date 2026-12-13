
# Requests Module

# Install the library before running:
# pip install requests

import requests


# 1. Making a GET Request - Fetch all posts

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print(response.status_code)
print(response.json())
print(response.text)


# 2. Fetching a Specific Post

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print(response.text)


# 3. Making a POST Request - Sending JSON Data

url = "https://jsonplaceholder.typicode.com/posts/"

data = {
    "title": "this is requests module",
    "body": "python requests module",
    "userId": 1
}

response = requests.post(url, json=data)

print(response.status_code)
print(response.json())


# 4. Making a GET Request - GitHub API

response = requests.get("https://api.github.com")

print(response.status_code)
print(response.text)


# 5. Passing Query Parameters

query_params = {
    "q": "python",
    "order": "desc"
}

response = requests.get(
    "https://github.com/search",
    params=query_params
)

print(response.url)
print(response.status_code)


# 6. Handling JSON Content

# GitHub API endpoint returns JSON data.

response = requests.get("https://api.github.com")

user_data = response.json()

print(user_data["current_user_url"])


# 7. Fetching GitHub User Information

url = "https://api.github.com/users/octocat"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

try:
    response = requests.get(url, headers=headers, timeout=5)

    response.raise_for_status()

    user_data = response.json()

    print(f"Profile Name: {user_data['name']}")
    print(f"Public Repos: {user_data['public_repos']}")

except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")

except requests.exceptions.RequestException as err:
    print(f"An error occurred: {err}")


# 8. Making a POST Request - Sending Form Data

form_data = {
    "username": "coder123"
}

response = requests.post(
    "https://httpbin.org/post",
    data=form_data,
    timeout=5
)

print(response.status_code)
print(response.json())


# 9. Making a POST Request - Sending JSON Payload

json_payload = {
    "username": "coder123",
    "active": True
}

response = requests.post(
    "https://httpbin.org/post",
    json=json_payload,
    timeout=5
)

print(response.json()["json"])


# 10. Custom Headers and Timeout

custom_headers = {
    "User-Agent": "MyCustomApp/1.0"
}

response = requests.get(
    "https://httpbin.org/get",
    headers=custom_headers,
    timeout=5
)

print(response.status_code)
print(response.json())
