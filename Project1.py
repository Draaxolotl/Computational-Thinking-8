import math
print("Hello User!")
print("what is your name?\n")
name = input("")
print("\nthis is a function to perform the complicated \nand convoluted operation known as the law of cosines\n")
print("this is an operation utilizing cosine (Obviously)\nabout triangles")
print("\n1:2 adjecent sides 1 angle\n2:3 sides\npick 1 or 2\n")
option = input("")
if option == ("1"):
    print("\nwhat is the angle?\n")
    Gamma = int(input())
    print("\nwhat is the first side?\n")
    a = int(input())
    print("\nwhat is the second side?\n")
    b = int(input())
    ans = (math.sqrt((a**2) + (b**2) - (2*a*b*math.cos(Gamma*(3.14/180)))))
    print("hey",name,",",ans,"is your third side!")
if option == ("2"):
    print("Hey but uhhhh sorry this is still under\nConstruction")