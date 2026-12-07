import os

while True:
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