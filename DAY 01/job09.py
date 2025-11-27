# Produit 1
nom1 = 'Pneu'
prix_unitaire1 = 99
stock1 = 100
print(f"Produit : {nom1}, Prix : {prix_unitaire1}$, Stock : {stock1}")

# Produit 2
nom2 = 'Jante'
prix_unitaire2 = 75
stock2 = 50
print(f"Produit : {nom2}, Prix : {prix_unitaire2}$, Stock : {stock2}")

# Achat produit 1
quantite_achat1 = int(input(f"Combien de {nom1} souhaites-tu acheter ? "))
stock1 = stock1 - quantite_achat1
print(f"Stock restant de {nom1} : {stock1}")

# Achat produit 2
quantite_achat2 = int(input(f"Combien de {nom2} souhaites-tu acheter ? "))
stock2 = stock2 - quantite_achat2
print(f"Stock restant de {nom2} : {stock2}")

# Inflation de 10%
prix_unitaire1 = prix_unitaire1 * 1.10
prix_unitaire2 = prix_unitaire2 * 1.10
print(f"Nouveau prix {nom1} après inflation : {prix_unitaire1}$")
print(f"Nouveau prix {nom2} après inflation : {prix_unitaire2}$")
