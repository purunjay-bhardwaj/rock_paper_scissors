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

if your_choice not in (0, 1, 2):
    print("error please try again :)")
else:
    computer_choice=random.randint(0,2)
    print(game_images[your_choice])
    print(f"Computer choose:{computer_choice}")
    print(game_images[computer_choice])

    if your_choice == computer_choice:
        print("Draw")
    elif (your_choice - computer_choice) % 3 == 1:
        print("you won")
    else:
        print("computer won")





