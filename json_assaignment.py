import json

# -------------------------------
# Task 1 — Build a JSON Structure
# -------------------------------

user_profile = {
    "name": "Benj",
    "age": 21,
    "email": "benj@example.com",
    "is_active": True,
    "skills": ["Python", "SQL", "JSON"]
}

# Convert dictionary to JSON string with indentation
json_string = json.dumps(user_profile, indent=4)

print("Task 1 Output:")
print(json_string)


# -------------------------------
# Task 2 — Parse an API Response
# -------------------------------

api_response = '{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'

# Convert JSON string → Python dictionary
parsed_data = json.loads(api_response)

username = parsed_data["data"]["username"]
score = parsed_data["data"]["score"]

print("\nTask 2 Output:")
print("Username:", username)
print("Score:", score)
print(f"User {username} scored {score} points")


# -------------------------------
# Task 3 — Handle Nested JSON
# -------------------------------

data = {
    "name": "Priya",
    "address": {
        "city": "Bengaluru",
        "state": "Karnataka",
        "zip": "560001"
    }
}

city = data["address"]["city"]
zip_code = data["address"]["zip"]

print("\nTask 3 Output:")
print("City:", city)
print("Zip:", zip_code)

# Add new key
data["address"]["country"] = "India"

print("\nUpdated JSON:")
print(json.dumps(data, indent=4))
