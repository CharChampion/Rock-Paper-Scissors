# Create a program to play rock, paper, and scissors. Use a random module to select from the given options Check whether the random guess matches the user’s answer
import random
a = str(input("Enter `R`, `P`, or `S`, for rock, paper, or scissors."))
generator = random.choice("RPS")
print(generator)
if generator == a:
    print("You have a tie.")
elif generator == "R" and a == "P":
    print("The computer won.")
elif generator == "P" and a == "R":
    print("You have won.")
elif generator == "S" and a == "R":
    print("You have won.")
elif generator == "R" and a == "S":
    print("The computer has won.")
elif generator == "P" and a == "S":
    print("You have won.")
elif generator == "S" and a == "P":
    print("the computer has won.")
else:
    print("Invalid Choice")