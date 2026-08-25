users = [
    {"name": "Alex", "email": "alex@example.com"},
    {"name": "Anna", "email": "anna@example.com"},
    {"name": "John", "email": "john@example.com"}
]

username = input("Enter user name: ")
result = "User not found"

for user in users:
    if user["name"] == username:
        result = "User found, Email: " + user["email"]

print(result)
    