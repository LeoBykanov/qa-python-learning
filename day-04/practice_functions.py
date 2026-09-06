def calculate_discount(price,discount_percent):
    return price -(price * (discount_percent/100))

print(calculate_discount(100,10))

def check_age(age):
    if age <18:
        return "Minor"
    elif age >=65:
        return "Senior"
    else:
        return "Adult"

print(check_age(17))
print(check_age(18))
print(check_age(19))
print(check_age(30))
print(check_age(64))
print(check_age(65))
print(check_age(99))
