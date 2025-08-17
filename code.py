rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
game_images=[rock,paper,scissors]

import random
your_choice=int(input("rock paper or scissors .choose by 0,1 or 2 respectively:"))
computer_choice=random.randint(0,2)
print(game_images[your_choice])
print(f"Computer choose:{computer_choice}")
print(game_images[computer_choice])
if your_choice==0:
    if computer_choice==0:
        print("Draw")
    if computer_choice==1:
        print("computer won")
    if computer_choice==2:
        print("you won")

if your_choice==1:
    if computer_choice==1:
        print("Draw")
    if computer_choice==2:
        print("computer won")
    if computer_choice==0:
        print("you won")

if your_choice==2:
    if computer_choice==2:
        print("Draw")
    if computer_choice==0:
        print("computer won")
    if computer_choice==1:
        print("you won")
else:
    print("error please try again :)")





