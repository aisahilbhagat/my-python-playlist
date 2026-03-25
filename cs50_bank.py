def process(answer):
    if answer.startswith("hello"):
       print("$0")
    elif answer.startswith("h"):
       print("$20")
    else:
       print("$100")

answer = input("Greetings: ").lower().strip()
process(answer)

# answer = input("Greetig: ").lower().strip()

# if answer.startswith("hello"):
#     print("$0")
# elif answer.startswith("h"):
#     print("$20")
# else:
#     print("$100")