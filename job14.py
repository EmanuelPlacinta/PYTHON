def my_long_word(nombre_min, chaine):
    mots_filtres = ""
    mot_courant = ""
    
    for caractere in chaine:
        if caractere == ' ' or caractere == ',' or caractere == '.':
            
            longueur = 0
            for _ in mot_courant:
                longueur += 1
            
            if longueur > nombre_min:
                mots_filtres += mot_courant
                mots_filtres += " "
            
            mot_courant = ""
        else:
            mot_courant += caractere
            
    if mot_courant:
        longueur = 0
        for _ in mot_courant:
            longueur += 1
            
        if longueur > nombre_min:
            mots_filtres += mot_courant

    if mots_filtres != "":
        
        resultat_final = ""
        
        taille_resultat = 0
        for _ in mots_filtres:
            taille_resultat += 1

        i = 0
        for caractere in mots_filtres:
            if i < taille_resultat - 1:
                resultat_final += caractere
            i += 1
        
        return resultat_final
    
    return mots_filtres


texte = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
resultat = my_long_word(3, texte)

print(f'Input : my_long_word(3, "{texte}")')
print(f'Output : "{resultat}"')