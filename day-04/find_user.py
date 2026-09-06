users = [
    {"name": "Alex", "email": "alex@example.com"},
    {"name": "Anna", "email": "anna@example.com"},
    {"name": "John", "email": "john@example.com"}
]

def find_user(users, search_name):

    for user in users:

        if user["name"] == search_name:
            return user

    return None

result = find_user(users, "Anna")

print(result)

result = find_user(users, "Peter")

print(result)

if result is None:
    print("User not found")
else:
    print("User found")