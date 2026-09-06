tests = [
    {
        "name": "Login API",
        "expected_status": 200,
        "actual_status": 200
    },
    {
        "name": "Create user API",
        "expected_status": 201,
        "actual_status": 201
    },
    {
        "name": "Payment API",
        "expected_status": 200,
        "actual_status": 500
    },
    {
        "name": "Profile API",
        "expected_status": 200,
        "actual_status": 404
    },
    {
        "name": "Delete user API",
        "expected_status": 204,
        "actual_status": 204
    }
]

def run_test(expected, actual):
    if expected == actual:
        return "PASS"
    else:
        return "FAIL"

def print_test_result(test):
    result = run_test(
        test["expected_status"],
        test["actual_status"]
    )
    print(test["name"], "-", result)

    if result == "FAIL":
        print("Expected:", test["expected_status"])
        print("Actual:", test["actual_status"])
    return result
print("Running tests...")

def print_summary(total, passed, failed):
    print()
    print("--- TEST SUMMARY ---")
    print()
    print("Total:", total)
    print("Passed:", passed)
    print("Failed:", failed)

passed = 0
failed = 0

for test in tests:
    result = print_test_result(test)
    if result == "PASS":
        passed += 1
    else:
        failed += 1

total = len(tests)
print_summary(total, passed, failed)