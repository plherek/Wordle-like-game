import os
import random

os.system("")

znaki = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
         "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z",
         "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

kod = random.sample(znaki, 4)

print("Zgadnij 4-znakowy kod. Wpisz Q, aby wyjść.")

while True:
    wpis = input("Podaj kod: ").upper()

    if wpis == "Q":
        print("Kod to:", "".join(kod))
        break

    proba = list(wpis)
    if len(proba) != 4 or any(z not in znaki for z in proba):
        print("Wpisz dokładnie 4 znaki (litery A-Z bez polskich znaków i cyfry).")
        continue

    for i in range(4):
        if proba[i] == kod[i]:
            kolor = "\033[30;42m"
        elif proba[i] in kod:
            kolor = "\033[30;43m"
        else:
            kolor = "\033[97;100m"
        print(f"{kolor} {proba[i]} \033[0m", end="")
    print()

    if proba == kod:
        print("Brawo, zgadłeś!")
        break