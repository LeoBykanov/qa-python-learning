def calculate_discount(subtotal):
    if subtotal >= 200:
        return subtotal * 0.20
    elif subtotal >= 100:
        return subtotal * 0.10
    else:
        return 0

price = float(input("Product price: "))
quantity = int(input("Quantity: "))

subtotal = price * quantity
discount = calculate_discount(subtotal)
total = subtotal - discount

if total < 100:
    Shipping = 10
else:
    Shipping = 0

total = total + Shipping

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Shipping", Shipping)
print("Total:", total)