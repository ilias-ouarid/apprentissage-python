import random

secret_number=random.randint(1,20)
print('im thinking about a number between 1 and 20')

for guesses_taken in range(1,3):
    print('take a guess')
    guess=int(input('>'))

    if guess<secret_number:
        print('your guess is too low')
    elif guess>secret_number:
        print('your guess is too hight')
    else:
        break

if secret_number==guess:
        print('good job, you win in '+str(guesses_taken)+' guesses')
else:
        print('nope, the number was '+str(secret_number))    
            
