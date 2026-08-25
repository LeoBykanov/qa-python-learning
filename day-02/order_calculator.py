Product_price = float(input("Product price"))
Quantity = int(input("Quantity"))
Subtotal = Product_price * Quantity
print("Subtotal", Subtotal)
if Subtotal >= 200:
    Discount = "20%"
    Total = Subtotal - (Subtotal*0.2)
    
elif Subtotal < 100:
   Discount = "0%"
   Total = Subtotal
else:
    Discount = "10%"
    Total = Subtotal - (Subtotal*0.1)
print("Discount", Discount )
if Total < 100:
    Shipping = 10
else:
    Shipping = 0
Total = Total + Shipping
print("Shipping", Shipping)
print("Total", Total)