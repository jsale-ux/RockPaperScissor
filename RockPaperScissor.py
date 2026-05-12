#create rock paper scissor game

import random
user_action = input ('Enter a choice of rock, paper, scissors: ')
possible_actions = ['rock', 'paper', 'scissors']
computer_action = random.choice(possible_actions)
print("You chose " + user_action + '.Computer chose ' + computer_action + '.' )
if computer_action == 'rock':

    if computer_action == 'rock':
        print('Both players selected' + user_action + '. It is a tie')
elif user_action == 'rock':
    if computer_action == 'scissors':
        print ('Rock smashes scissors. You win')
    else:
        print('Paper cover rocks. You lose')

elif user_action == 'scissors':
    if computer_action == 'paper':
        print ('Scissor cuts the papers You win')
    else:
        print('Rock smashes scissors. You lose')

elif user_action == 'paper':
    if computer_action == 'rock':
        print ('Paper cover the rock. You win')
    else:
        print('Scissors cut paper. You lose')
