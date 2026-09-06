digits = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

def has_digits(password):

    for character in password:

        if character in digits:
            return True

    return False

def validate_password(password):

    if len(password) >= 8 and has_digits(password):
        return True
    else:
        return False

print(validate_password("123"))
print(validate_password("python123"))
print(validate_password("longpassword"))