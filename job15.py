def arrondir_et_trier_sans_fonction_systeme(L_flottante):
    L_entiers = []
    
    for nombre in L_flottante:
        partie_entiere = int(nombre)
        
        decimal = nombre - partie_entiere
        
        if 0.5 <= decimal:
            arrondi = partie_entiere + 1
        else:
            arrondi = partie_entiere
        
        L_entiers.append(arrondi)

    
    taille = 0
    for _ in L_entiers:
        taille += 1
        
    for i in range(taille):
        for j in range(taille - i - 1):
            if L_entiers[j] > L_entiers[j+1]:
                L_entiers[j], L_entiers[j+1] = L_entiers[j+1], L_entiers[j]
                
    return L_entiers

L_originale = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]
L_triee = arrondir_et_trier_sans_fonction_systeme(L_originale)

print(L_triee)