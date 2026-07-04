"""
CRM Intelligence Platform
Carga de CSVs generados con Python a la base de datos PostgreSQL.
schema.sql y seed.sql ya se corrieron manualmente en pgAdmin.
"""
 
import os
from pathlib import Path
 
import psycopg2
from dotenv import load_dotenv
 
load_dotenv()
 
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
 
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "client_encoding": "utf8",
}
 
# Orden de carga: respeta las foreign keys
TABLES = [
    ("companies", "companies.csv", "company_id, company_name, industry, country, city, website, employees"),
    ("contacts", "contacts.csv", "contact_id, company_id, source_id, first_name, last_name, email, phone, job_title, lead_status, lead_score"),
    ("products", "products.csv", "product_id, product_name, category, description, price, is_active"),
    ("deals", "deals.csv", "deal_id, contact_id, product_id, owner_id, amount, stage, expected_close_date, created_at"),
    ("activities", "activities.csv", "activity_id, contact_id, activity_type, page_url, device, source, activity_timestamp, notes"),
    ("email_events", "email_events.csv", "event_id, contact_id, campaign_id, event_type, event_timestamp"),
]
 
 
def load_csv(conn, table, filename, columns):
    filepath = DATA_DIR / filename
    with conn.cursor() as cur:
        with open(filepath, "r", encoding="utf-8") as f:
            cur.copy_expert(
                f"COPY {table}({columns}) FROM STDIN WITH CSV HEADER DELIMITER ','",
                f
            )
    conn.commit()
    print(f"OK - Cargado {filename} -> {table}")
 
 
def reset_sequences(conn):
    seq_map = {
        "companies": "company_id",
        "contacts": "contact_id",
        "products": "product_id",
        "deals": "deal_id",
        "activities": "activity_id",
        "email_events": "event_id",
    }
    with conn.cursor() as cur:
        for table, id_col in seq_map.items():
            cur.execute(
                f"SELECT setval('{table}_{id_col}_seq', (SELECT MAX({id_col}) FROM {table}))"
            )
    conn.commit()
    print("OK - Secuencias reiniciadas")
 
 
def main():
    conn = psycopg2.connect(**DB_CONFIG)
 
    print("== Cargando CSVs generados con Python ==")
    for table, filename, columns in TABLES:
        load_csv(conn, table, filename, columns)
 
    print("\n== Reiniciando secuencias ==")
    reset_sequences(conn)
 
    conn.close()
    print("\nOK - Base de datos poblada exitosamente")
 
 
if __name__ == "__main__":
    main()
 