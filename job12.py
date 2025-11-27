def trier_liste_sans_fonction_systeme(L):
    taille = 0
    for _ in L:
        taille += 1
        
    for i in range(taille):
        for j in range(taille - i - 1):
            
            if L[j] > L[j+1]:
                L[j], L[j+1] = L[j+1], L[j]
    
    return L

L_originale = [42, 11, 7, 39, 2]
liste_triee = trier_liste_sans_fonction_systeme(L_originale)

print(liste_triee)