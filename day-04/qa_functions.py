status_codes = [200, 201, 404, 500, 204]

def check_status(status_code):

    if status_code < 400:
        return "PASS"
    else:
        return "FAIL"


for status in status_codes:
    result = check_status(status)

    print(status, result)