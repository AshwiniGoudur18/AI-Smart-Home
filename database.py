import sqlite3

def create_table():
    conn = sqlite3.connect("smart_home.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calculations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            appliance TEXT,
            watt REAL,
            hours REAL,
            rate REAL,
            daily_units REAL,
            monthly_units REAL,
            monthly_bill REAL
        )
    """)

    conn.commit()
    conn.close()


def save_calculation(appliance, watt, hours, rate,
                     daily_units, monthly_units, monthly_bill):

    conn = sqlite3.connect("smart_home.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO calculations
        (appliance, watt, hours, rate,
         daily_units, monthly_units, monthly_bill)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (appliance, watt, hours, rate,
          daily_units, monthly_units, monthly_bill))

    conn.commit()
    conn.close()


create_table()