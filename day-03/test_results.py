tests = [
    {"name": "Login test", "status": "passed"},
    {"name": "Registration test", "status": "passed"},
    {"name": "Payment test", "status": "failed"},
    {"name": "Logout test", "status": "passed"},
    {"name": "Profile update test", "status": "failed"},
    {"name": "Email test", "status": "skipped"}
]
passed = 0
failed = 0
skipped = 0
for test in tests:
    print( test["name"]," - ", test["status"])
    if test["status"] == "passed":
        passed += 1
    elif test["status"] == "skipped":
        skipped += 1
    else:
        failed += 1
        
print("--- TEST SUMMARY ---")
print("Total:", len(tests))
print("Passed:", passed)
print("Failed:", failed)
print("Skipped", skipped)