montant_initial = 10000
print(f"Montant initial de l'investissement : {montant_initial}$")
taux_rendement1 = 1.4
print(f'Taux de rendement annuel : {taux_rendement1}%')
rendement = montant_initial * (1 + taux_rendement1 / 100)
gain = rendement - montant_initial
total = rendement
print (f'Gain : {gain}$')
print(f'Somme totale : {total}$')
invest = total + 5000
print (f"Montant de l'investissement : {invest}$")
taux_rendement2 = taux_rendement1 + 2 
rd = invest * (1 + taux_rendement2 / 100)
gain2 = rd - invest
total2 = rd
print (f'Gain : {gain2}$')
print(f'Somme totale : {total2}$')
retrait = total2 - (total2 * 0.1)
print(f'Somme totale apres retrait : {retrait}$')
taux_rendement3 = taux_rendement2 - 1
rd2 = retrait * (1 + taux_rendement3 / 100)
gain3 = rd2 - retrait
total3 = rd2 
print (f'Gain : {gain3}$')
print(f'Somme totale : {total3}$')