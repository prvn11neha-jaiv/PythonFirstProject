import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game_images=[rock,paper,scissors]
user_selected_value=int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors \n"))
if user_selected_value>=0 and user_selected_value<=2:
    print(game_images[user_selected_value])

print("Computer chose: ")
computer_selected_value=random.randint(0,2)
if computer_selected_value>=0 and computer_selected_value<=2:
    print(game_images[computer_selected_value])

if user_selected_value>2 or user_selected_value<0:
    print("You've entered invalid number. You lose!")
elif user_selected_value==computer_selected_value:
    print("It\'s a draw!")
elif user_selected_value==0 and computer_selected_value==2:
    print("You win!")
elif user_selected_value==0 and computer_selected_value==1:
    print("You lose!")
elif user_selected_value==1 and computer_selected_value==0:
    print("You win!")
elif user_selected_value == 2 and computer_selected_value == 0:
    print("You lose!")
elif user_selected_value == 1 and computer_selected_value == 2:
    print("You lose!")