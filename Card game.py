# Values
#```````````````````````````````````````````````````````````````````````````````````````````````````
title = (".------..------..------..------.     .------..------..------..------.\n\
|C.--. ||A.--. ||R.--. ||D.--. |.-.  |G.--. ||A.--. ||M.--. ||E.--. |\n\
| :/\: || (\/) || :(): || :/\: ((5)) | :/\: || (\/) || (\/) || (\/) |\n\
| :\/: || :\/: || ()() || (__) |'-.-.| :\/: || :\/: || :\/: || :\/: |\n\
| '--'C|| '--'A|| '--'R|| '--'D| ((1)) '--'G|| '--'A|| '--'M|| '--'E|\n\
`------'`------'`------'`------'  '-'`------'`------'`------'`------'\n")

c1 = (" _____\n|1    |\n|     |\n|  o  |\n|     |\n|____1|\n")
c2 = (" _____\n|2    |\n|  o  |\n|     |\n|  o  |\n|____2|\n")
c3 = (" _____\n|3    |\n|  o  |\n|  o  |\n|  o  |\n|____3|\n")
c4 = (" _____\n|4    |\n| o o |\n|     |\n| o o |\n|____4|\n")
c5 = (" _____\n|5    |\n| o o |\n|  o  |\n| o o |\n|____5|\n")
c6 = (" _____\n|6    |\n| o o |\n| o o |\n| o o |\n|____6|\n")
c7 = (" _____\n|7    |\n| o o |\n|o o o|\n| o o |\n|____7|\n")
c8 = (" _____\n|8    |\n|o o o|\n| o o |\n|o o o|\n|____8|\n")
c9 = (" _____\n|9    |\n|o o o|\n|o o o|\n|o o o|\n|____9|\n")
c10 = (" _____\n|10 o |\n|o o o|\n|o o o|\n|o o o|\n|___10|\n")
#'c' means card
#These are illustrations of the cards

# Functions
#```````````````````````````````````````````````````````````````````````````````````````````````````
def top_5_players():
    file = open("Card Game Scores.txt", "r")
    data = file.readlines()
    data = sorted(data, reverse = True)
    print("Top Five Scores")
    print("```````````````")
    print("First Place", data[0])
    print("Second Place", data[1])
    print("Third Place", data[2])
    print("Fourth Place", data[3])
    print("Fifth Place", data[4])
    
#Displays the top five players name and score

def name_generator():
    name = input("Enter your username: ")
    return name
#Generates players names

def authenticator():
    age = int(input("Enter age: "))
    if age > 10:
        authenticated = True
        return authenticated
    else:
        authenticated = False
        return authenticated
#This determines if the player is able to play the game depending on their age.

def card_take():
    import random
    random.shuffle(deck)
    input(" _____\n|     |\n|     |\n|  &  |\n|     |\n|_____|\nTake card\n")
    card_printer(deck[0])
    input(" _____\n|     |\n|     |\n|  &  |\n|     |\n|_____|\nTake card\n")
    card_printer(deck[1])
    return deck[0], deck[1]#deck[0] is player1 card deck[1] is player2 card
#The code for taking a card from a deck

def card_printer(x):
    if x.count("1"):
        if x.count("r"):
            print(c1+"(red)\n")
        if x.count("y"):
            print(c1+"(yellow)\n")
        if x.count("b"):
            print(c1+"(black)\n")
    elif x.count("2"):
        if x.count("r"):
            print(c2+"(red)\n")
        if x.count("y"):
            print(c2+"(yellow)\n")
        if x.count("b"):
            print(c2+"(black)\n")
    elif x.count("3"):
        if x.count("r"):
            print(c3+"(red)\n")
        if x.count("y"):
            print(c3+"(yellow)\n")
        if x.count("b"):
            print(c3+"(black)\n")
    elif x.count("4"):
        if x.count("r"):
            print(c4+"(red)\n")
        if x.count("y"):
            print(c4+"(yellow)\n")
        if x.count("b"):
            print(c4+"(black)\n")
    elif x.count("5"):
        if x.count("r"):
            print(c5+"(red)\n")
        if x.count("y"):
            print(c5+"(yellow)\n")
        if x.count("b"):
            print(c5+"(black)\n")
    elif x.count("6"):
        if x.count("r"):
            print(c6+"(red)\n")
        if x.count("y"):
            print(c6+"(yellow)\n")
        if x.count("b"):
            print(c6+"(black)\n")
    elif x.count("7"):
        if x.count("r"):
            print(c7+"(red)\n")
        if x.count("y"):
            print(c7+"(yellow)\n")
        if x.count("b"):
            print(c7+"(black)\n")
    elif x.count("8"):
        if x.count("r"):
            print(c8+"(red)\n")
        if x.count("y"):
            print(c8+"(yellow)\n")
        if x.count("b"):
            print(c8+"(black)\n")
    elif x.count("9"):
        if x.count("r"):
            print(c9+"(red)\n")
        if x.count("y"):
            print(c9+"(yellow)\n")
        if x.count("b"):
            print(c9+"(black)\n")
    elif x.count("10"):
        if x.count("r"):
            print(c10+"(red)\n")
        if x.count("y"):
            print(c10+"(yellow)\n")
        if x.count("b"):
            print(c10+"(black)\n")
#Determines what card to print based on the card the player selected

def winner_of_round(x, y):#x is the parameter for player1 and y is the parameter for player2
    if x.count("r") and y.count("r"):
        if x > y:
            return p1name
        if y > x:
            return p2name
    if x.count("y") and y.count("y"):
        if x > y:
            return p1name
        if y > x:
            return p2name
    if x.count("b") and y.count("b"):
        if x > y:
            return p1name
        if y > x:
            return p2name
    if x.count("r") and y.count("b"):
        return p1name
    if x.count("b") and y.count("r"):
        return p2name
    if x.count("y") and y.count("r"):
        return p1name
    if x.count("r") and y.count("y"):
        return p2name
    if x.count("b") and y.count("y"):
        return p1name
    if x.count("y") and y.count("b"):
        return p2name
#Determines the winner of the round
#If cards are the same colour then whoever has the greater number wins
#If cards are not the same colour the tables below determines the winner based on the cards colour
# _______________________________
# |Card      |Card    |Winner   |
# |----------|--------|---------|
# |Red       |Black   |Red      |
# |Yellow    |Red     |Yellow   |
# |Black     |Yellow  |Black    |
# -------------------------------

# Gameplay
#```````````````````````````````````````````````````````````````````````````````````````````````````
game = True
while game == True:
    p1cards = []#Cards player1 owns
    p2cards = []#Cards player2 owns
    deck = ["r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10",\
          "y1", "y2", "y3", "y4", "y5", "y6", "y7", "y8", "y9", "y10",\
          "b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "b10", ]
    #'r' means red, 'y' means yellow and 'b' means black
    #The number after the letter is the card number
    print(title)
    input("Enter any key to play\n")
    p1name = name_generator()
    p1_authentication = authenticator()
    p2name = name_generator()
    p2_authentication = authenticator()
    if p1_authentication == True and p2_authentication == True:
        print("Authenticated")
    else:
        print("Not all players are authenticated\n")
        continue

    while deck != []:
        cards = card_take()
        round_result = winner_of_round(cards[0], cards[1])#cards[0] is player 1's card and cards[1] is player 2's card
        if  round_result == p1name:
            print("{} won the round!".format(p1name))
            p1cards.append(cards[0])
            p1cards.append(cards[1])
            deck.remove(cards[0])
            deck.remove(cards[1])
            print(p1cards)
            print(p2cards)
        if  round_result == p2name:
            print("{} won the round!".format(p2name))
            p2cards.append(cards[0])
            p2cards.append(cards[1])
            deck.remove(cards[0])
            deck.remove(cards[1])
            print(p1cards)
            print(p2cards)
    if len(p1cards) > len(p2cards):
        print("Congratulations {} for winning the game with {} cards and {} has {} cards!".format(p1name, len(p1cards), p2name, len(p2cards)))
        file = open('Card Game Scores.txt', 'a')
        file.write(str(len(p1cards)))# writes winner's number of cards
        file.write(" ")
        file.write(p1name)# writes name of winner
        file.write("\n")
        file.close()
    if len(p2cards) > len(p1cards):
        print("Congratulations {} for winning the game with {} cards and {} has {} cards!".format(p2name, len(p2cards), p1name, len(p1cards)))
        file = open('Card Game Scores.txt', 'a')
        file.write(str(len(p2cards)))# writes winner's number of cards
        file.write(" ")
        file.write(p2name)# writes name of winner
        file.write("\n")
        file.close()

    top_5_players()
    end = ""
    while end != ("y") or end != ("n"):
        end = input("Would you like to play again?\n")
        end.lower()
        if end.count("n"):
            print("Very Well\nThanks for playing my game!")
            game = False
            break
        if end.count("y"):
            game = True
            break
    else:
        continue
            
        
        
        

    















