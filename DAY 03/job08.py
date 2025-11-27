print("--- Détermination du Type de Triangle ---")
print("Veuillez introduire trois longueurs pour les côtés du triangle (a, b, c).")
try:
    a = float(input("Longueur a : "))
    b = float(input("Longueur b : "))
    c = float(input("Longueur c : "))
except ValueError:
    print("Erreur : Les valeurs doivent être numériques.")
    exit()

if a <= 0 or b <= 0 or c <= 0:
    print("Non constructible (Les longueurs doivent être positives)")
    exit()

if (a + b > c) and (a + c > b) and (b + c > a):
    print("\nLe triangle est constructible.")
    
    cotes = sorted([a, b, c])
    x, y, z = cotes[0], cotes[1], cotes[2]
    
    type_triangle = "Quelconque"
    epsilon = 1e-9

    if x == y and y == z:
        type_triangle = "Équilatéral"
    elif x == y or y == z or x == z:
        type_triangle = "Isocèle"
    
    # Test pour Triangle Rectangle (Pythagore)
    if abs(x**2 + y**2 - z**2) < epsilon:
        if type_triangle == "Isocèle":
            type_triangle = "Rectangle et Isocèle"
        else:
            type_triangle = "Rectangle"

    print(f"Type de triangle : {type_triangle}")

else:
    print("\nNon constructible (La somme des deux plus petits côtés n'est pas supérieure au troisième côté).")