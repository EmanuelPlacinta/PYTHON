def verifier_nombre(nombre):
    if nombre > 0:
        print("positif")
    elif nombre < 0:
        print("négatif")
    else:
        print("nul")

verifier_nombre(5)
verifier_nombre(-10)
verifier_nombre(0)
verifier_nombre(42)
verifier_nombre(-1)