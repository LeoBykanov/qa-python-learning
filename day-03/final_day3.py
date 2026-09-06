tests = [
    {"name": "Login", "status_code": 200},
    {"name": "Registration", "status_code": 201},
    {"name": "Payment", "status_code": 500},
    {"name": "Profile", "status_code": 404},
    {"name": "Logout", "status_code": 204}
]
passed = 0
failed = 0
for test in tests:
    if test["status_code"] >= 400:
        status = "FAIL"
        failed += 1
    else:
        status = "PASS"
        passed += 1


    print(test["name"], status)
print("--- RESULTS ---")
print("Total:", len(tests))
print("Passed", passed)
print("Failed", failed) 