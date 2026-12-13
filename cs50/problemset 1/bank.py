greetings = input().strip().lower()

if greetings == "hello":
    print("$0")
elif greetings[0] == "h":
    print("$20")
else:
    print("$100")