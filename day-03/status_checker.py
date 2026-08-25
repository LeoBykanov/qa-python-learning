status_codes = [200, 201, 404, 200, 500, 403, 200]
passed = 0
failed = 0
for status in status_codes:
    if status <400:
        print(status, "PASS")
        passed = passed + 1
    else:
        print(status, "FAIL")
        failed = failed + 1
print("Passed:", passed)
print("Failed:", failed)