"""
Medicijn Voorraad Tracker

Portfolio project gemaakt met Python en SQLite.
Ontwikkeld om medicatiebeheer binnen mijn gezin te ondersteunen.
"""

import os
from datetime import datetime
# Database en functies importeren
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

# Schema's voor ochtend- en avondmedicatie
OCHTENDSCHEMA = {}
AVONDSCHEMA = {}

# Toon het hoofdmenu
def show_menu():
    print("\n===== HOOFD MENU =====")
    print("1. Medicijn toevoegen")
    print("2. Medicijn verwijderen")
    print("3. Medicijn dosering wijzigen")
    print("4. Medicijnlijst tonen")
    print("5. Medicijn toedienen")
    print("6. Voorraad aanpassen")
    print("7. Afsluiten")

# Toon het menu voor medicatie toedienen
def show_toedienen_menu():
    print("\n===== TOEDIENEN MENU =====")
    print("1. Ochtend medicatie toedienen")
    print("2. Avond medicatie toedienen")
    print("3. Ochtendschema beheren")
    print("4. Avondschema beheren")
    print("5. Enkel medicijn toedienen")
    print("6. Terug naar Hoofdmenu")

# Voeg een nieuw medicijn toe aan de database
def add_medicijn():
    naam = input("Medicijnnaam: ")
    dosering = float(input("Dosering: "))
    eenheid = input("Eenheid: (mg / ml / tablet): ")
    voorraad = int(input("Voorraad: "))
    bestelgrens = int(input("Bestelgrens: "))

    voeg_medicijn_toe(naam, dosering, eenheid, voorraad, bestelgrens)

    print("Medicijn toegevoegd.")

# Verwijder een medicijn op basis van ID
def verwijder_medicijn_menu():
    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return
    
    show_medicijnlijst()
    try:
        medicijn_id = int(input("\nWelk ID wil je verwijderen? "))

        verwijder_medicijn(medicijn_id)

        print("Medicijn verwijderd.")

    except ValueError:
        print("Ongeldig ID.")

# Wijzig de dosering van een bestaand medicijn
def wijzig_medicijn():
    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return

    show_medicijnlijst()

    try:
        medicijn_id = int(input("\nWelk ID wil je de dosering wijzigen? "))
        medicijn = haal_enkel_medicijn_op(medicijn_id)

        if medicijn is None:    
            print("Medicijn met dit ID bestaat niet.")
            return

        print(f"Huidige dosering van {medicijn[1]}: {medicijn[2]}{medicijn[3]}")

        nieuwe_dosering = float(input("Wat is de nieuwe dosering?: "))
        if nieuwe_dosering <= 0:
            print("Dosering moet groter zijn dan 0.")
            return

        wijzig_dosering(medicijn_id, nieuwe_dosering)

        print("Medicijn dosering gewijzigd.")

    except ValueError:
        print("Ongeldige invoer (gebruik alleen cijfers).")

# Toon het geselecteerde medicatieschema
def show_schema(lijst):
    if lijst == OCHTENDSCHEMA:
        naam = "OCHTENSCHEMA"
    else:
        naam = "AVONDSCHEMA"
    print(f"\n==================== {naam} ====================")

    if len(lijst) == 0:
        print("Nog geen medicijnen toegevoegd aan deze lijst")
        return

    print(f"{'ID':<5}{'Naam':<20}{'Dosering':<10}")
    print("-" * 65)

    for medicijn_id in lijst:
        medicijn = haal_enkel_medicijn_op(medicijn_id)

        if medicijn is None:
            continue

        medicijn_id, naam, dosering, eenheid = medicijn
        print(f"{medicijn_id:<5}{naam:<20}{str(dosering)}{eenheid:<10}")
    
    print("-" * 65)

# Voeg medicijnen toe aan een ochtend- of avondschema
def schema_beheren(keuze):
    if keuze is OCHTENDSCHEMA:
        schema = OCHTENDSCHEMA
        naam = "ochtendschema"
    else:
        schema = AVONDSCHEMA
        naam = "avondschema"
    show_schema(schema)
    while True:

        invoer = input(f"Welke medicijn wilt u toevoegen in het {naam}? (ID nummer of 'E' voor einde): ")
        if invoer.lower() == "e":
            return

        aantal = int(input(f"Aantal: "))

        try:
            medicijn_id = int(invoer)
            medicijn_naam = haal_enkel_medicijn_op(medicijn_id)
            if medicijn_naam is None:
                print("voer een geldig id in")
                continue
            if medicijn_id in schema:
                print("Medicijn staat al in de lijst")
                continue
            print(medicijn_naam)
            OCHTENDSCHEMA[medicijn_id] = aantal

        except ValueError:
            print("Voer een geldig ID in.")

        print(schema)
        input(...)

# Dien alle medicijnen uit een schema toe
def schema_toedienen(keuze):
    if keuze is OCHTENDSCHEMA:
        schema = OCHTENDSCHEMA
        naam = "ochtendschema"
    else:
        schema = AVONDSCHEMA
        naam = "avondschema"

    for medicijn_id in schema:
        medicijn_toegediend(medicijn_id, schema[medicijn_id])

# Toon alle medicijnen uit de database
def show_medicijnlijst():
    print("\n==================== MEDICIJNLIJST ====================")
    print(datetime.today().strftime("%A %d/%m/%Y \n"))

    medicijnen = haal_medicijnen_op()

    if len(medicijnen) == 0:
        print("Geen medicijnen gevonden.")
        return

    print(f"{'ID':<5}{'Naam':<20}{'Dosering':<10}{'Voorraad':<10}{'Bestelgrens'}")
    print("-" * 65)

    for medicijn_id, naam, dosering, eenheid, voorraad, bestelgrens in medicijnen:
        print(f"{medicijn_id:<5}{naam:<20}{str(dosering)}{eenheid:<10}{voorraad:<10}{bestelgrens}")
    
    print("-" * 65)

# Verwerkt de keuzes uit het toedieningsmenu
def keuze_medicijn_toedienen():
    keuze_gebruiker = input("Maak uw keuze: ")
    if keuze_gebruiker == "1":
        schema_toedienen(OCHTENDSCHEMA)
    elif keuze_gebruiker =="2":
        schema_toedienen(AVONDSCHEMA)
    elif keuze_gebruiker =="3":
        schema_beheren(OCHTENDSCHEMA)
    elif keuze_gebruiker =="4":
        schema_beheren(AVONDSCHEMA)
    elif keuze_gebruiker =="5":
        enkel_medicijn_toedienen()
    elif keuze_gebruiker =="6":
        return
    else:
        print("Geen geldige invoer")

# Dien één specifiek medicijn toe
def enkel_medicijn_toedienen():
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

# Pas handmatig de voorraad van een medicijn aan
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

# Hoofdprogramma
def main():
    create_database()

    while True:
        clear_screen()

        print("="*15, " Medicijntracker ", "="*15)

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
            show_medicijnlijst()
            show_toedienen_menu()
            keuze_medicijn_toedienen()                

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