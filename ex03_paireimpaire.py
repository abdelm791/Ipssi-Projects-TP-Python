nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)
impaire = 0
paire = 0
for n in nombres :
    if n % 2 == 0:
        paire += 1
    else :
        impaire += 1
        
print (paire, impaire)