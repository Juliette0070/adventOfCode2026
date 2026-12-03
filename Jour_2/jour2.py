import os
import sys

# récupération du fichier (lecture)
path = os.path.dirname(sys.argv[0])
fichier = open(path + "/input")
contenu = fichier.read().replace("\n", "")

# suite
suite = "roygbv"*len(contenu)
total = 0

for l in contenu:
    total+=1
    while l != suite[total]:
        total+=1

print(total)

def s(val):
    if val == "r": return 0
    elif val == "v": return 1
    elif val == "b": return 2
    elif val == "g": return 3
    elif val == "y": return 4
    elif val == "o": return 5


# réarangé
rearange = "".join(sorted(contenu, key=s))

totalR = 0

for l in rearange:
    totalR+=1
    while l != suite[totalR]:
        totalR+=1

print(totalR)

# fermeture du fichier
fichier.close()