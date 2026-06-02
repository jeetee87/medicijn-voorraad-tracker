import os
from datetime import datetime
from medicijnen import (
    create_database,
    voeg_medicijn_toe,
    verwijder_medicijn,
    haal_enkel_medicijn_op,
    wijzig_dosering,
    haal_medicijnen_op,
    medicijn_toegediend,
    update_voorraad
)

def clear_screen():
    os.system("cls")

def show_menu():
    print("\n===== MENU =====")
    print("1. Medicijn toevoegen")
    print("2. Medicijn verwijderen")
    print("3. Medicijn dosering wijzigen")
    print("4. Medicijnlijst tonen")
    print("5. Medicijn toedienen")
    print("6. Voorraad aanpassen")
    print("7. Afsluiten")


def add_medicijn():
    naam = input("Medicijnnaam: ")
    dosering = float(input("Dosering: "))
    eenheid = input("Eenheid: (mg / ml / tablet): ")
    voorraad = int(input("Voorraad: "))
    bestelgrens = int(input("Bestelgrens: "))

    voeg_medicijn_toe(naam, dosering, eenheid, voorraad, bestelgrens)

    print("Medicijn toegevoegd.")

def verwijder_medicijn_menu():
    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return
    
    show_medicijnlijst()

    try:
        id = int(input("\nWelk ID wil je verwijderen? "))

        verwijder_medicijn(id)

        print("Medicijn verwijderd.")

    except ValueError:
        print("Ongeldig ID.")

def wijzig_medicijn():
    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return

    show_medicijnlijst()

    try:
        id = int(input("\nWelk ID wil je de dosering wijzigen? "))
        medicijn = haal_enkel_medicijn_op(id)

        if medicijn is None:
            print("Medicijn met dit ID bestaat niet.")
            return

        print(f"Huidige dosering van {medicijn[1]}: {medicijn[2]}{medicijn[3]}")

        nieuwe_dosering = int(input("Wat is de nieuwe dosering?: "))

        wijzig_dosering(id, nieuwe_dosering)

        print("Medicijn dosering gewijzigd.")

    except ValueError:
        print("Ongeldige invoer (gebruik alleen cijfers).")

def show_medicijnlijst():
    print("\n==================== MEDICIJNLIJST GEORGE ====================")
    print(datetime.today().strftime("%A %d/%m/%Y \n"))

    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return

    print(f"{'ID':<5}{'Naam':<20}{'Dosering':<10}{'Voorraad':<10}{'Bestelgrens'}")
    print("-" * 65)

    for id, naam, dosering, eenheid, voorraad, bestelgrens in medicijnen:
        print(f"{id:<5}{naam:<20}{str(dosering)}{eenheid:<10}{voorraad:<10}{bestelgrens}")
    
    print("-" * 65)

def medicijn_toedienen_menu():
    show_medicijnlijst()

    try:
        id = int(input("\nMedicijn ID: "))
        aantal = int(input("Aantal toegediend: "))

        gelukt, gegevens = medicijn_toegediend(id, aantal)

        if gelukt:
            naam, voorraad, bestelgrens = gegevens

            print("Medicijn toegediend.")
            print(f"Nieuwe voorraad: {voorraad}")

            if voorraad <= bestelgrens:
                print("\n***** WAARSCHUWING *****")
                print(f"{naam} moet worden besteld.")
                print(f"Huidige voorraad: {voorraad}")
                print(f"Bestelgrens: {bestelgrens}")

        else:
            print("Medicijn niet gevonden of onvoldoende voorraad.")

    except ValueError:
        print("Ongeldige invoer.")


def voorraad_aanpassen_menu():
    show_medicijnlijst()

    try:
        id = int(input("\nMedicijn ID: "))
        voorraad = int(input("Nieuwe voorraad: "))

        if voorraad < 0:
            print("Voorraad mag niet negatief zijn.")
            return

        update_voorraad(id, voorraad)

        print("Voorraad bijgewerkt.")

    except ValueError:
        print("Ongeldige invoer.")


def main():
    create_database()

    while True:
        clear_screen()

        print("="*15, "Medicijntracker George Timmers", "="*15)

        show_medicijnlijst()

        show_menu()

        keuze = input("Maak uw keuze: ")

        if keuze == "1":
            add_medicijn()
            input("\nDruk op Enter om verder te gaan...")

        elif keuze == "2":
            verwijder_medicijn_menu()
            input("\nDruk op Enter om verder te gaan...")
        
        elif keuze == "3":
            wijzig_medicijn()
            input("\nDruk op Enter om verder te gaan...")

        elif keuze == "4":
            show_medicijnlijst()
            input("\nDruk op Enter om verder te gaan...")

        elif keuze == "5":
            medicijn_toedienen_menu()
            input("\nDruk op Enter om verder te gaan...")

        elif keuze == "6":
            voorraad_aanpassen_menu()
            input("\nDruk op Enter om verder te gaan...")

        elif keuze == "7":
            print("Programma afgesloten.")
            break

        else:
            print("Ongeldige keuze.")
            input("\nDruk op Enter om verder te gaan...")


if __name__ == "__main__":
    main()