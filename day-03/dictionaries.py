users = [
    {
        "name": "Alex",
        "age": 40
    },
    {
        "name": "Anna",
        "age": 25
    },
    {
        "name": "John",
        "age": 17
    }
]
for user in users:
    if user ["age"] >= 18:
        print(user["name"],"- Adult")
    else:
     print(user["name"],"-Minor")