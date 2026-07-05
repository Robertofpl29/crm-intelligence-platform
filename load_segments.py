"""
load_segments.py

Carga data/customer_segments.csv (generado por rfm_clustering.py)
a la tabla customer_segments en Postgres. Si un contacto ya tenia
un segmento guardado, lo actualiza (por eso usamos upsert).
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

CSV_PATH = os.path.join("data", "customer_segments.csv")

UPSERT_QUERY = """
    INSERT INTO customer_segments
        (contact_id, recency_days, frequency, monetary, cluster, segment_label, pca_x, pca_y)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (contact_id) DO UPDATE SET
        recency_days = EXCLUDED.recency_days,
        frequency = EXCLUDED.frequency,
        monetary = EXCLUDED.monetary,
        cluster = EXCLUDED.cluster,
        segment_label = EXCLUDED.segment_label,
        pca_x = EXCLUDED.pca_x,
        pca_y = EXCLUDED.pca_y,
        computed_at = CURRENT_TIMESTAMP
"""


def main():
    df = pd.read_csv(CSV_PATH)

    records = df[[
        "contact_id", "recency_days", "frequency", "monetary",
        "cluster", "segment_label", "pca_x", "pca_y"
    ]].values.tolist()

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.executemany(UPSERT_QUERY, records)
    conn.commit()

    print(f"Cargados/actualizados {len(records)} segmentos en customer_segments.")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
