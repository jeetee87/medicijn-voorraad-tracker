from datetime import datetime

from medicijnen import (
    create_database,
    voeg_medicijn_toe,
    haal_medicijnen_op,
    verwijder_medicijn,
    medicijn_toegediend,
    update_voorraad
)


def show_menu():
    print("\n===== MENU =====")
    print("1. Medicijn toevoegen")
    print("2. Medicijn verwijderen")
    print("3. Medicijnlijst tonen")
    print("4. Medicijn toedienen")
    print("5. Voorraad aanpassen")
    print("6. Afsluiten")


def add_medicijn():
    naam = input("Medicijnnaam: ")
    dosering = float(input("Dosering: "))
    eenheid = input("Eenheid: (mg / ml / tablet): ")
    voorraad = int(input("Voorraad: "))
    bestelgrens = int(input("Bestelgrens: "))

    voeg_medicijn_toe(naam, dosering, eenheid, voorraad, bestelgrens)

    print("Medicijn toegevoegd.")


def show_medicijnlijst():
    print("\n============== MEDICIJNLIJST GEORGE ==============")
    print(datetime.today().date())

    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return

    print(f"{'ID':<5}{'Naam':<20}{'Dosering':<10}{'Voorraad':<10}{'Bestelgrens'}")
    print("-" * 65)

    for id, naam, dosering, eenheid, voorraad, bestelgrens in medicijnen:
        print(f"{id:<5}{naam:<20}{str(dosering) + eenheid:<10}{voorraad:<10}{bestelgrens}")


def verwijder_medicijn_menu():
    show_medicijnlijst()

    try:
        id = int(input("\nWelk ID wil je verwijderen? "))

        verwijder_medicijn(id)

        print("Medicijn verwijderd.")

    except ValueError:
        print("Ongeldig ID.")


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

            # HIER komt de waarschuwing
            if voorraad <= bestelgrens:
                print()
                print("***** WAARSCHUWING *****")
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

        update_voorraad(id, voorraad)

        print("Voorraad bijgewerkt.")

    except ValueError:
        print("Ongeldige invoer.")


def main():
    create_database()

    print("==== Medicijntracker George Timmers ====")

    while True:

        show_menu()

        keuze = input("Maak uw keuze: ")

        if keuze == "1":
            add_medicijn()

        elif keuze == "2":
            verwijder_medicijn_menu()

        elif keuze == "3":
            show_medicijnlijst()

        elif keuze == "4":
            medicijn_toedienen_menu()

        elif keuze == "5":
            voorraad_aanpassen_menu()

        elif keuze == "6":
            print("Programma afgesloten.")
            break

        else:
            print("Ongeldige keuze.")


if __name__ == "__main__":
    main()