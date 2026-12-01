import os
import sys

# récupération du fichier (lecture)
path = os.path.dirname(sys.argv[0])
fichier = open(path + "/input")

# initialiser le dico des valeurs
vals = dict()

ligne = fichier.readline()
while ligne != "":
    val = int(ligne)
    # si val n'est pas dans le dico, mettre val à 0
    vals.setdefault(val, 0)
    # ajouter 1 à val
    vals[val] += 1
    ligne = fichier.readline()

# trier les valeurs par ordre décroissant de nb d'apparition
sorted_vals = sorted(vals.items(), key=lambda item: item[1], reverse=True)

# multiplier les 3 vals qui apparaissent le plus
res = sorted_vals[0][0] * sorted_vals[1][0] * sorted_vals[2][0]
print(sorted_vals[0][0], "*", sorted_vals[1][0], "*", sorted_vals[2][0], "=", res)

# multiplier les 3vals qui apparaissent le moins
res = sorted_vals[-1][0] * sorted_vals[-2][0] * sorted_vals[-3][0]
print(sorted_vals[-1][0], "*", sorted_vals[-2][0], "*", sorted_vals[-3][0], "=", res)

# fermeture du fichier
fichier.close()