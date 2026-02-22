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
scissor = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random

#User's Choice :
user_input = int(input("choose 0 for Rock, 1 for Paper or 2 for scissor\n"))

print(f"You chose : {user_input}\n")
if user_input in [0, 1, 2]:   
    if user_input == 0:
        print(rock)
    if user_input == 1:
        print(paper)
    if user_input == 2:
        print(scissor)
else: 
    print("Invalid input, please change the input you gave.")
    exit()

#Computer's Choide :
comp_choice = random.randint(0,2)
print(f"Computer chose: {comp_choice}\n")
if comp_choice == 0:
    print(rock)
if comp_choice == 1:
    print(paper)
if comp_choice == 2:
    print(scissor)

#Now, how to compare and decide who wins the game? : 
if user_input == comp_choice :
    print("Its a Draw")
elif (user_input == 0 and comp_choice == 2) or \
     (user_input == 1 and comp_choice == 0) or \
     (user_input == 2 and comp_choice == 1) :
    print("You Won!")
else: 
    print("you Lost, try again!")
