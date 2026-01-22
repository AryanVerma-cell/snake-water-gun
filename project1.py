import random

choices = ["snake", "water", "gun"]
computer = random.choice(choices)

user = input("Enter snake, water or gun: ").lower()

print("Computer chose:", computer)
print("You chose:", user)

if user == computer:
    print("It's a Draw!")
elif user == "snake" and computer == "water":
    print("You Win!")
elif user == "water" and computer == "gun":
    print("You Win!")
elif user == "gun" and computer == "snake":
    print("You Win!")
else:
    print("Computer Wins!")
