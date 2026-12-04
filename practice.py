import random
PlayerName = input("What is your name?")
print("Hello", PlayerName,"this is a game of rock, paper, scissors!")
ValidInput = False
while ValidInput == False:
    PlayerInput = input("What do you play? (uppercase letter of what you play)")
    BotInput = random.randint(1, 3)
    Scissor = False
    Rock = False
    Paper = False
    if BotInput == 1:
        Scissor = True
    elif BotInput == 2:
        Rock = True
    elif BotInput == 3:
        Paper = True
    if Rock == True:
        if PlayerInput == ("S"):
            print(PlayerName,"you lose ToT")
        if PlayerInput == ("P"):
            print(PlayerName,"your win :D")
        if PlayerInput == ("R"):
            print(PlayerName,"you tie, Play again!")
    elif Scissor == True:
        if PlayerInput == ("P"):
            print(PlayerName,"you lose ToT")
        if PlayerInput == ("R"):
            print(PlayerName,"your win :D")
        if PlayerInput == ("S"):
            print(PlayerName,"you tie, Play again!")
    elif Paper == True:
        if PlayerInput == ("R"):
            print(PlayerName,"you lose ToT")
        if PlayerInput == ("S"):
            print(PlayerName,"your win :D")
        if PlayerInput == ("P"):
            print(PlayerName,"you tie, Play again!")
