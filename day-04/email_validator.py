emails = [
    "alex@example.com",
    "wrong-email",
    "anna@gmail.com",
    "test@example",
    "john@test.org"
]

def validate_email(email):

    if "@" in email and "." in email:
        return True 
    else:
        return False

for email in emails:
    result = validate_email(email)
    if result:
            status = "VALID"
    else:
            status = "INVALID"
    print(email, "-", status)