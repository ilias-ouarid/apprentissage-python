
print('quel est ton annee de naissance?')
annee_actuelle=2027
annee_de_naissance=input('>')
age=annee_actuelle-int(annee_de_naissance)

print('en 2027, tu auras '+str(age)+' ans')

if age< 18:
    print('tu es mineur')
else:
    print('tu es majeur')
    
