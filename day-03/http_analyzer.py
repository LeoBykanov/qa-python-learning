responses = [
    {"url": "/login", "status": 200},
    {"url": "/users", "status": 200},
    {"url": "/payment", "status": 500},
    {"url": "/profile", "status": 404},
    {"url": "/logout", "status": 204}
]
successful = 0
errors = 0
for response in responses:
    if response ["status"] < 400:
        status = "OK"
        successful += 1
    else:
        status = "ERROR"
        errors += 1 
    print(response["url"], "-", response["status"], status)
print("--- SUMMARY ---")
print("Total requests:", len(responses))
print("Successful:", successful)
print("Errors:", errors)