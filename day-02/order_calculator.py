Product_price = float(input("Product price"))
Quantity = int(input("Quantity"))
Subtotal = Product_price * Quantity
print("Subtotal", Subtotal)
if Subtotal >= 200:
    print("Discount 20%")
    print("Total", (Subtotal - (Subtotal*0.2)))
elif Subtotal < 100:
   Discount = 0
   print("Discount 0%")
else:
    Discount = 0.1
    print("Discount 10%")