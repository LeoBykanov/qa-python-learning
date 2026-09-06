tests = [
    {"name": "Login", "expected": 200, "actual": 200},
    {"name": "Registration", "expected": 201, "actual": 201},
    {"name": "Payment", "expected": 200, "actual": 500},
    {"name": "Profile", "expected": 200, "actual": 404},
    {"name": "Logout", "expected": 204, "actual": 204}
]

def check_test(expected, actual):
    if expected == actual:

         return "PASS"
    else:
         return "FAIL"

def print_test_result(test):
    result = check_test(
        test["expected"],
        test["actual"]
    )
    print(test["name"], "-", result)

    if result == "FAIL":
        print("Expected:", test["expected"])
        print("Actual:", test["actual"])

passed = 0
failed = 0

for test in tests:

    print_test_result(test)

    result = check_test(
        test["expected"],
        test["actual"]
    )

    if result == "PASS":
        passed += 1
    else:
        failed += 1

print()
print("--- TEST SUMMARY ---")
print()
print("Total:", len(tests))
print("Passed:", passed)
print("Failed:", failed)
