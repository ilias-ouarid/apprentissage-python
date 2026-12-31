import sys
erreur=0
while True:
    
    
    print('mot de passe:')
    mot_de_passe=input('>')

    if mot_de_passe=='casa2027':
        break
    erreur=erreur+1
    print('mot de passe incorrect')

    if erreur==3:
        sys.exit()
print('acces autorise!')

    
