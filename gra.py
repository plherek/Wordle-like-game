def sprawdz(wpis, kod, znaki):
    proba = list(wpis)

    if len(proba) != 4 or any(z not in znaki for z in proba):
        return False, False, [], []

    zielone = []
    zolte = []

    for i in range(4):
        if proba[i] == kod[i]:
            zielone.append(i)
        elif proba[i] in kod:
            zolte.append(i)

    wygrana = proba == list(kod)

    return True, wygrana, zielone, zolte