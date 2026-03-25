def greatquestion():
    answer = answermain(input("What is the answer to the Great question to the Life, the universe and life? ").lower().strip().replace(" ","").replace("-","").replace("_",""))
    if answer:
        print("Yes")
    else:
        print("No")

def answermain(a):
    if a == "fortytwo" or a == "42":
        return True
    else:
        return False
    
greatquestion()