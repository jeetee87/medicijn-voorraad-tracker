# Medicijn Tracker

Een Python applicatie voor het beheren van medicijnvoorraden met SQLite als database.

---

## Over het project

Dit project is ontstaan vanuit een persoonlijke situatie. Binnen mijn gezin hebben we te maken met het Dravet-syndroom bij mijn jongste zoon - een combinatie van zware epilepsie/ autisme en ontwikkelingsachterstand, waardoor medicijnbeheer en voorraadbewaking een belangrijk onderdeel van het dagelijks leven is.

Omdat het soms lastig was om op tijd nieuwe medicatie te bestellen, heb ik deze applicatie ontwikkeld om inzicht te krijgen in voorraadniveaus en tijdig te kunnen signaleren wanneer medicijnen opnieuw besteld moeten worden.

Dit project is daarnaast onderdeel van mijn zelfstudie in softwareontwikkeling als carrièreswitcher vanuit de muziekwereld naar IT.

---

## Functionaliteiten

* Medicijnen toevoegen aan de database
* Medicijnen verwijderen
* Overzicht van alle medicijnen tonen
* Medicijnen toedienen (voorraad wordt automatisch verlaagd)
* Instelbare bestelgrens per medicijn
* Automatische waarschuwing bij lage voorraad
* Ondersteuning voor verschillende eenheden (mg, ml, tabletten)

---

## Gebruikte technologieën

* Python 3
* SQLite
* SQL (CRUD-operaties)
* Modulaire code structuur
* Command-line interface (CLI)

### Database operaties

* CREATE (tabel aanmaken)
* INSERT (toevoegen)
* SELECT (ophalen)
* UPDATE (aanpassen)
* DELETE (verwijderen)

---

## Projectstructuur

```text id="p1struct"
medicijn-tracker/
│
├── main.py            # Gebruikersinterface en menu
├── medicijnen.py      # Database logica
├── README.md          # Projectdocumentatie
├── .gitignore         # Bestanden uitsluiten van Git
└── medicijnen.db      # SQLite database (lokaal)
```

---

## Installatie

### Vereisten

* Python 3.10+
* Git (optioneel)

### Repository clonen

```bash id="clone1"
git clone https://github.com/jeetee87/medicijn-tracker.git
```

### Project starten

```bash id="run1"
cd medicijn-tracker
python main.py
```

---

## Voorbeeld gebruik

```text id="example1"
==== Medicijn Tracker ====

1. Medicijn toevoegen
2. Medicijn verwijderen
3. Medicijnlijst tonen
4. Medicijn toedienen
5. Afsluiten
```

### Voorbeeld waarschuwing

```text id="warning1"
Medicijn toegediend.
Nieuwe voorraad: 28

***** WAARSCHUWING *****

Depakine moet worden besteld.
Huidige voorraad: 28
Bestelgrens: 30
```

---

## Wat ik heb geleerd

Tijdens dit project heb ik ervaring opgedaan met:

* Python programmeren in de praktijk
* Werken met SQLite databases
* SQL queries schrijven en begrijpen
* CRUD-functionaliteit implementeren
* Applicaties structureren in meerdere modules
* Werken met gebruikersinvoer en CLI-applicaties
* Probleemoplossend werken vanuit een echte use-case

---

## Toekomstige verbeteringen

* Toedieningshistorie bijhouden (logging per medicijn)
* Medicijnen kunnen aanpassen (edit functionaliteit)
* Zoekfunctie voor medicijnen
* Export naar CSV of Excel
* Grafische interface (GUI)
* Notificaties bij lage voorraad
* Automatische rapportages

---

## Over mij

Ik ben een professioneel muzikant die zich via zelfstudie ontwikkelt richting softwareontwikkeling. Dit project is onderdeel van mijn leertraject als carrièreswitcher naar de IT.

Mijn focus ligt op het bouwen van praktische applicaties die echte problemen oplossen, terwijl ik mijn kennis van Python en software engineering verder ontwikkel.

---

## Licentie

Dit project is gemaakt voor educatief en persoonlijk gebruik.
