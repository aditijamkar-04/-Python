"""
requests Module:
The requests module is used to send HTTP requests and communicate with websites and APIs.
Requests is a Python library used to send HTTP requests and interact with web APIs. 
It allows us to retrieve data, send data, update resources, and delete resources from a server.
1. What is an API?
2. What is HTTP?
3. Installing and importing requests.
4. GET request.
5. POST request.
6. PUT and PATCH requests.
7. DELETE request.
8. Status codes.
9. JSON responses.
10. API integration with Python.

EX:
For example:
- Fetch weather information.
- Retrieve user details from an API.
- Send login information to a server.
- Connect a Flask application to another service.
- Fetch data in JSON format.

pip install requests
import requests

Understanding HTTP methods:
Method	  Purpose	                Example
GET	      Retrieve data	          Fetch student details
POST	    Create new data	        Register a student
PUT	      Replace existing data	  Replace student details
PATCH	    Partially update data	  Update student email
DELETE	  Delete data	            Remove student record

EX:
#1 GET request:
import requests
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
print(response.status_code)
print(response.text)

#2  Working with JSON data:
import requests
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
data = response.json()
print(data["name"])
print(data["email"])
print(data["city"] if "city" in data else "City not available")

#3  POST request:
import requests
data = {
    "name": "Amit",
    "age": 22,
    "course": "AI"
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/users",
    json=data
)
print(response.status_code)
print(response.json())

#4  PUT request:
import requests
data = {
    "name": "Rahul",
    "age": 23
}
response = requests.put(
    "https://jsonplaceholder.typicode.com/users/1",
    json=data
)
print(response.status_code)
print(response.json())

#5  PATCH request:
import requests
data = {
    "name": "Priya"
}
response = requests.patch(
    "https://jsonplaceholder.typicode.com/users/1",
    json=data
)
print(response.status_code)
print(response.json())

#6  DELETE request:
import requests
response = requests.delete(
    "https://jsonplaceholder.typicode.com/users/1"
)
print(response.status_code)

#7  Handling errors:
import requests
try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )
    response.raise_for_status()
    print(response.json())
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Connection error")
except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)
except requests.exceptions.RequestException as e:
    print("Request failed:", e)


Questions:
Q1. Send a GET request and print the status code.
Q2. Fetch a user's name and email.
Q3. Fetch all users and count them.
Q4. Check whether an API request was successful.
Q5. Fetch all users and display only their names.
Q6. Fetch user details using a dynamic user ID.
Q7. Send student information using POST.
Q8. Update a user's name using PATCH.
Q9. Fetch all users and display their names with email addresses.
Q10. Fetch all posts and count how many posts belong to each user.
Q11. Fetch posts and display only posts belonging to user ID 1.
Q12. Fetch users and find the user with a particular username.
Q13. Fetch a post using its ID and display its title and body.
Q14. Fetch all users and display users whose email ends with .biz.
Q15. Create a function that fetches user details and handles API errors.

"""

#1
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )
    return response.status_code
print(py())

#2
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )
    data = response.json()
    return data["name"], data["email"]
print(py())

#3
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    data = response.json()
    return len(data)
print(py())

#4
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )
    if response.ok:
        return "Request Successful"
    else:
        return "Request Failed"
print(py())

#5
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    data = response.json()
    return [user["name"] for user in data]
print(py())

#6
import requests
def py(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)
    if response.ok:
        data = response.json()
        return data["name"], data["email"]
    return "User not found"
print(py(2))

#7
import requests
def py(name, age, course):
    data = {
        "name": name,
        "age": age,
        "course": course
    }
    response = requests.post(
        "https://jsonplaceholder.typicode.com/users",
        json=data
    )
    return response.status_code, response.json()
print(py("Amit", 22, "AI"))

#8
import requests
def py(user_id, name):
    response = requests.patch(
        f"https://jsonplaceholder.typicode.com/users/{user_id}",
        json={"name": name}
    )
    return response.status_code, response.json()
print(py(1, "Amit Sharma"))

#9
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    data = response.json()
    result = []
    for user in data:
        result.append((user["name"], user["email"]))
    return result
print(py())

#10
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
    data = response.json()
    result = {}
    for post in data:
        user_id = post["userId"]
        result[user_id] = result.get(user_id, 0) + 1
    return result
print(py())

#11
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts"
    )
    data = response.json()
    result = []
    for post in data:
        if post["userId"] == 1:
            result.append(post["title"])
    return result
print(py())

#12
import requests
def py(username):
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    data = response.json()
    for user in data:
        if user["username"].lower() == username.lower():
            return user
    return "User not found"
print(py("Bret"))

#13
import requests
def py(post_id):
    response = requests.get(
        f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    )
    if response.ok:
        data = response.json()
        return data["title"], data["body"]
    return "Post not found"
print(py(5))

#14
import requests
def py():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )
    data = response.json()
    result = []
    for user in data:
        if user["email"].endswith(".biz"):
            result.append(user["name"])
    return result
print(py())

#15
import requests
def py(user_id):
    try:
        response = requests.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        return {
            "name": data["name"],
            "email": data["email"],
            "city": data["address"]["city"]
        }
    except requests.exceptions.RequestException:
        return "API request failed"
print(py(1))
