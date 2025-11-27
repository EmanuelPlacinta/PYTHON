def supprimer_doublons_sans_fonction_systeme(L):
    L_sans_doublons = []
    
    for element in L:
        
        est_deja_present = False
        for element_sans_doublon in L_sans_doublons:
            if element == element_sans_doublon:
                est_deja_present = True
                break
        
        if not est_deja_present:
            L_sans_doublons.append(element)
            
    return L_sans_doublons

L_originale = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
L_filtree = supprimer_doublons_sans_fonction_systeme(L_originale)

print(L_filtree)