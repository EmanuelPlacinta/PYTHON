for valeur in range(2, 1001) :
    for i in range (2, valeur) :
        if (valeur%i) == 0 :
            break
    else :
        print (valeur)