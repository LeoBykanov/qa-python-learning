def classify_status(status_code):
    if 200 <= status_code <= 299:
        return "SUCSESS"
    elif 300 <= status_code <= 399:
        return "REDIRECT"
    elif 400 <= status_code <= 499:
        return "CLIENT ERROR"
    elif 500 <= status_code <= 599:
        return "SERVER ERROR"
    else:
        return "UNKNOWN"


print(classify_status(199))
print(classify_status(200))
print(classify_status(299))
print(classify_status(300))
print(classify_status(399))
print(classify_status(400))
print(classify_status(499))
print(classify_status(500))
print(classify_status(559))
print(classify_status(600))