users = [
    {"name": "Alex", "age": 40, "active": True},
    {"name": "Anna", "age": 25, "active": True},
    {"name": "John", "age": 17, "active": False},
    {"name": "Maria", "age": 35, "active": False}
]
true = 0
false = 0
for user in users:
    if user["active"]:
            true += 1
            status = "ACTIVE"
    else:
            false += 1
            status = "INACTIVE"
    print( user["name"], "-", status)

print("--- SUMMARY ---")
print("Total users:", len(users))
print("Active:", true)
print("Inactive:", false)