import sqlite3

DB_NAME = "medicijnen.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS medicijnen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT NOT NULL,
            dosering INTEGER NOT NULL,
            eenheid TEXT NOT NULL,
            voorraad INTEGER NOT NULL,
            bestelgrens INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def voeg_medicijn_toe(naam, dosering, eenheid, voorraad, bestelgrens):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO medicijnen
        (naam, dosering, eenheid, voorraad, bestelgrens)
        VALUES (?, ?, ?, ?, ?)
    """, (naam, dosering, eenheid, voorraad, bestelgrens))

    conn.commit()
    conn.close()


def verwijder_medicijn(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM medicijnen
        WHERE id = ?
    """, (id,))

    conn.commit()
    conn.close()

def haal_enkel_medicijn_op(id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, naam, dosering, eenheid
        FROM medicijnen
        WHERE id = ?
    """, (id,))

    toon_medicijn = cursor.fetchone()
    conn.close()

    return toon_medicijn

def wijzig_dosering(id, nieuwe_dosering):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE medicijnen
        SET dosering = ?
        WHERE id = ?
    """, (nieuwe_dosering, id))

    conn.commit()
    conn.close()

def haal_medicijnen_op():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, naam, dosering, eenheid, voorraad, bestelgrens
        FROM medicijnen
        ORDER BY naam
    """)

    medicijnen = cursor.fetchall()

    conn.close()

    return medicijnen


def medicijn_toegediend(id, aantal=1):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE medicijnen
        SET voorraad = voorraad - ?
        WHERE id = ?
        AND voorraad >= ?
    """, (aantal, id, aantal))

    if cursor.rowcount == 0:
        conn.close()
        return False, None

    cursor.execute("""
        SELECT
            naam,
            voorraad,
            bestelgrens
        FROM medicijnen
        WHERE id = ?
    """, (id,))

    gegevens = cursor.fetchone()

    conn.commit()
    conn.close()

    return True, gegevens


def update_voorraad(id, nieuwe_voorraad):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE medicijnen
        SET voorraad = ?
        WHERE id = ?
    """, (nieuwe_voorraad, id))

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_database()
    print("Database gemaakt")