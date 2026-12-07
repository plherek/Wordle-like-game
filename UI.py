import os
from silnik import losowanie
from gra import sprawdz

os.system("")

CZERWONY = "\033[91m"
RESET = "\033[0m"

TLO_ZIELONE = "\033[42m"
TLO_ZOLTE   = "\033[43m"
TLO_CZERWONE   = "\033[41m"
CZARNY_TEKST = "\033[30m"



def NapisStart():
    napis_s = "|   Witamy w grze Wordlelike!   |"
    global ilos_z
    ilos_z = len(napis_s)
    print("\n/" + "=" * (ilos_z - 2) + "\\")
    print(napis_s)
    print("\\" + "=" * (ilos_z - 2) + "/\n")

def InpUzyt():
    print("=" * ilos_z)
    print()
    print("=" * ilos_z)
    print("\033[2A", end="")

    wpis = input("Wpisz tu słowo: ".center(ilos_z - 10))
    print()

    return wpis

def BlednyInp(wpis):

    ilosc_z_p = True

    while ilosc_z_p:
        if len(wpis) > 4:
            d = "Podałeś/aś za dużo znaków !!!"
            print()
            print(f"{CZERWONY}{d.center(ilos_z)}{RESET}")
            print()
            wpis = InpUzyt()
        elif len(wpis) < 4:
            m = "Podałeś/aś za mało znaków !!!"
            print()
            print(f"{CZERWONY}{m.center(ilos_z)}{RESET}")
            print()
            wpis = InpUzyt()
        else:
            ilosc_z_p = False

    return wpis

def tlo(zielone, zolte, wpis):

    nowy_wpis = ""

    for x in range(len(wpis)):
        if x in zielone:
            nowy_wpis += f"{TLO_ZIELONE}{CZARNY_TEKST}{wpis[x]}{RESET}"
        elif x in zolte:
            nowy_wpis += f"{TLO_ZOLTE}{CZARNY_TEKST}{wpis[x]}{RESET}"
        else:
            nowy_wpis += f"{TLO_CZERWONE}{CZARNY_TEKST}{wpis[x]}{RESET}"

    margines = " " * ((ilos_z - len(wpis) * 3) // 2)
    return margines + nowy_wpis

def Koniec(wygrana, kod):
    print()
    print("=" * ilos_z)
    print(("Wygrałeś!!!" if wygrana else "Przegrałeś!").center(ilos_z))
    print(f"Kodem było: {kod}".center(ilos_z))
    print("=" * ilos_z)



def main():
    kod = losowanie()
    NapisStart()

    wygrana = False
    while not wygrana:
        wpis = BlednyInp(InpUzyt())

        poprawny, wygrana, zielone, zolte = sprawdz(wpis, kod, wpis)

        print()
        print(tlo(zielone, zolte, wpis))
        print()

    Koniec(wygrana, kod)


main()
