def convert(a="Are you fking stupid just follow the instruction :( :)"):
    a = a.replace(":)","🙂")
    a = a.replace(":(", "🙁")
    return a

def main():
    akl = input("Enter your happy or sad sentence wiht :( or :): ")
    a = convert(akl)
    print(a)

main()


