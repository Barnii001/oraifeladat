import random

számok = []  # számok a lista beépített függvényével létrehozunk egy üres listát

mennyiseg = int(input("Hany szamot szeretnel: ")) #int(input()) beolvassa a felhasználótól a számokat és egész számmá alakítja őket
minimum = int(input("Mi a legkisebb?: "))
maximum = int(input("Mi a legnagyobb: "))

for x in range(mennyiseg): # for ciklus amely a mennyiseg változó értékéig fut
    számok.append(random.randint(minimum, maximum))

print(f"Ezek a számok: {számok}") 

#1. módszer: for ciklus indexszel
for i in range(len(számok)):
    print(f"Index {i}: {számok[i]}")

#2. módszer: for-in ciklus
for szam in számok: 
    print(f"Szám: {szam}")

# Keresés
keresett = int(input("Melyik számot keresed?: "))
if keresett in számok: # ha a keresett szám benne van a listában, akkor printeli hogy megtalálta a számot
    print(f"Megtaláltam! Index: {számok.index(keresett)}")
else: # else: Ha nem találta a számot, akkor printeli hogy nem találta meg
    print("Nem találtam meg.")