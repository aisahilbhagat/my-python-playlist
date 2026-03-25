light = 299792458
# e = mc**2
def main():
    name = input("Whats you name you piece of shit: ")
    mass = int(input(f"Enter the mass {name}: "))
    return mass
    # global mass

def emc2():
    mass = main()
    ans = mass * pow(light,2) # or mass * (light ** 2)
    print(f"ENERGY = {ans}")

emc2()

# name = input("Whats you name you piece of shit: ")
# mass = int(input(f"Enter the mass {name}: "))
# ans = mass = mass * pow(light,2)
# print(ans)
    
 