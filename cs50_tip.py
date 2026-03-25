def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

    


def dollars_to_float(d):
    d = d.replace("$","")
    d = float(d)
    return d
    
    


def percent_to_float(p):
    p = p.replace("%","")
    p = float(p)/100
    return p
    


main()


# dollars = input("How much was the meal? ")
# percent = input("What percentage would you like to tip? ")


# dollars = dollars.replace("$","")
# print(dollars)
# dollars = float(dollars)
# print(dollars)

# percent = percent.replace("%","")
# print(percent)

# percent = float(percent)
# print(percent)


# tip = dollars * percent/100
# print(f"Leave ${tip:.2f}")
