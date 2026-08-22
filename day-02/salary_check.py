salary = int(input("Enter desired monthly salary:"))
if salary < 1000:
    print("Below target")
elif salary > 1000:
    print("Above target")
else:
    print("Target reached")