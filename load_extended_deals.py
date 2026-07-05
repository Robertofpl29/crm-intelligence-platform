"""
load_extended_deals.py

Carga data/deals_extended.csv a la tabla `deals` de Postgres.
No usamos deal_id (es SERIAL, Postgres lo autogenera).
"""

import os

import pandas as pd
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "options": "-c lc_messages=C",
}

CSV_PATH = os.path.join("data", "deals_extended.csv")

INSERT_QUERY = """
    INSERT INTO deals (contact_id, product_id, owner_id, amount, stage,
                        expected_close_date, created_at, closed_at)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""


def main():
    df = pd.read_csv(CSV_PATH)
    # la columna 'archetype' es solo informativa, no existe en la tabla deals
    df = df.drop(columns=["archetype"], errors="ignore")

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    records = df[[
        "contact_id", "product_id", "owner_id", "amount", "stage",
        "expected_close_date", "created_at", "closed_at"
    ]].where(pd.notnull(df), None).values.tolist()

    cur.executemany(INSERT_QUERY, records)
    conn.commit()

    print(f"Insertados {cur.rowcount} deals en la tabla 'deals'.")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
