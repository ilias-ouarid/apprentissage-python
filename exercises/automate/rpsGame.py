import random,sys
print('ROCK ,PAPER, SCISSOR ')

#THESE VARIABLES KEEP TRACK OF WINS , LOSSES, AND TIES
wins=0
losses=0
ties=0

while True: #the main game loop
    print('%s wins, %s losses, %s ties' %(wins,losses,ties))
    while True: #player input loop
        print('enter your move: (r)ock  (p)aper (s)cissor, or (q)uit')
        player_move=input('>')
        if player_move=='q':
            sys.exit()
        if player_move=='r' or player_move=='p' or player_move=='s':
            break
        print('type one of r, p, s, or q')    

#display what the player choose
    if player_move=='r':
        print('rock versus....')
    elif player_move=='p':
        print('PAPER versus....')
    elif player_move=='s':
        print('SCISSOR versus....')

#display what the computer choose
    move_number= random.randint(1,3)
    if move_number==1:
        computer_move='r'
        print('rock')
    elif move_number==2:
        computer_move='p'
        print('paper')
    elif move_number==3:
        computer_move='s'
        print('scissors')  

    # Display and record the win/loss/tie:

    if player_move==computer_move:
        print('it is a tie')
        ties=ties+1
    elif player_move=='s' and computer_move=='p':
        print('its a win')
        wins=wins+1
    elif player_move=='r' and computer_move=='s':
        print('its a win')
        wins=wins+1  
    elif player_move=='p' and computer_move=='r':
        print('its a win')
        wins=wins+1
    elif player_move=='p' and computer_move=='s':
        print('its a lose')
        losses=losses+1
    elif player_move=='s' and computer_move=='r':
        print('its a lose')
        losses=losses+1  
    elif player_move=='r' and computer_move=='p':
        print('its a lose')
        losses=losses+1