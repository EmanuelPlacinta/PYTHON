def verifier_parite(nombre):
    if not isinstance(nombre, int):
        return
    
    if nombre <= 0:
        return
        
    if nombre % 2 == 0:
        print(f"{nombre} est pair.")
    else:
        print(f"{nombre} est impair.")

verifier_parite(10)
verifier_parite(7)
verifier_parite(42)
verifier_parite(0)
verifier_parite(-5)
verifier_parite(3.5)