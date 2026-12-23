
player1 = input("Do you want to play the game of 21?")
computer = input("Computer player: ")

print(f"Player one: {player1}")
print(f"Computer game: {computer}")

player1Choise = []
computerChoise = []

if player1 == "yes" and computer == 'yes':
    player1 = input("Enter a number: ")
    player1Choise.append(player1)
else:
    print("No player wants to play")     
    
print(str(player1Choise))