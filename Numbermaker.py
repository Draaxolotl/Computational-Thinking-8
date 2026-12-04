import math
print("Welcome to AZURE Interface!")
print("Please enter access code:")
print("")
Pass = input("")
Azure = False
if Pass == ("AZUREBLUE"):
    print("")
    print("Welcome to the AZURE Interface user.")
    Log = True
    Azure = True
else:
    print("Pass not recognised, please reload program and try again")
print("\nTo use AZURE, input an operation type, \nif you are a new user, please type 'HELP' \nfor instructions:")

while Azure == True:
    print("")
    ot = input("")
    if ot == ("HELP"):
        print("\nThis is a mathmatics engine\nfor doing complicated calculations\nthat nobody wants to do.\nfor a list of commands, type:\nHELP_ADVANCED")
    if ot == ("HELP_ADVANCED"):
        print("\n-TRIANGLE\n-COORDINATE\n-EXPONENTS\n-SLOT MACHINE")
    if ot == ("TRIANGLE"):
        print("")
        print("1:side and angle\n2:3 sides\npick 1 or 2")
        tri = ("")
        
            