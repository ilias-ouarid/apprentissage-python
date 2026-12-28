# this is a guess the number game

import random
secret_number=random.randint(1,20)
print('i am thinkimg of a number between 1 and 20.')

# ask the player to guess 6 times.

for guesses_taken in range(1,7):
    print('take a guess.')
    guess=int(input('>'))

    if guess<secret_number:
        print('your guess is too low.')
    elif guess>secret_number:
        print('your guess is too high.')
    else:
        break

if guess==secret_number:
    print('good job '+'you got it in '+str(int(guesses_taken))+' guess')
else:
    print('nope. the number was'+str(int(secret_number)))
