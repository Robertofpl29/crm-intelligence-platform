"""
extend_deals_data.py

Generar un historial de deals "Closed Won" con variación realista de
Recencia y Frecuencia, para que el RFM + K-Means tenga sentido.

Sin esto, si cada contacto tiene 1-2 deals nada más, Frequency casi
no varía y el clustering no va a encontrar segmentos interesantes.

Arquetipos simulados (mismo espíritu que tu proyecto 1, con Faker):
  - VIP        (15%): 6-12 compras en los últimos 24 meses, tickets altos
  - Leales     (30%): 3-5 compras en los últimos 18 meses
  - Nuevos     (25%): 1 compra reciente (últimos 1-3 meses)
  - En riesgo  (20%): 2-4 compras, pero la última hace 8-14 meses
  - Inactivos  (10%): 1 compra vieja, hace 18-24 meses, y nada más

Salida: data/deals_extended.csv (mismo folder que usaste en el proyecto 1)
Este CSV se carga a Postgres con load_extended_deals.py
"""

import os
import random
from datetime import datetime, timedelta

import pandas as pd
import psycopg2
from dotenv import load_dotenv
from faker import Faker

load_dotenv()
fake = Faker()
random.seed(42)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    # Fuerza mensajes de error de Postgres en formato simple (sin acentos)
    # para evitar un bug de psycopg2 en Windows con locale en español.
    "options": "-c lc_messages=C",
}

TODAY = datetime.now()
OUTPUT_PATH = os.path.join("data", "deals_extended.csv")

ARCHETYPES = {
    "vip":        {"weight": 0.15, "n_deals": (6, 12), "recency_days": (1, 60),   "amount_mult": (1.5, 3.0)},
    "leal":       {"weight": 0.30, "n_deals": (3, 5),  "recency_days": (30, 150), "amount_mult": (1.0, 1.8)},
    "nuevo":      {"weight": 0.25, "n_deals": (1, 1),  "recency_days": (1, 90),   "amount_mult": (0.8, 1.3)},
    "en_riesgo":  {"weight": 0.20, "n_deals": (2, 4),  "recency_days": (240, 420),"amount_mult": (0.9, 1.5)},
    "inactivo":   {"weight": 0.10, "n_deals": (1, 1),  "recency_days": (540, 730),"amount_mult": (0.7, 1.2)},
}

WON_STAGE = "Closed Won"


def fetch_reference_data():
    """Trae contact_id, product_id (con precio) y user_id existentes."""
    conn = psycopg2.connect(**DB_CONFIG)
    contacts = pd.read_sql("SELECT contact_id FROM contacts", conn)
    products = pd.read_sql("SELECT product_id, price FROM products WHERE is_active = TRUE", conn)
    users = pd.read_sql("SELECT user_id FROM users", conn)
    conn.close()
    return contacts["contact_id"].tolist(), products, users["user_id"].tolist()


def pick_archetype():
    names = list(ARCHETYPES.keys())
    weights = [ARCHETYPES[n]["weight"] for n in names]
    return random.choices(names, weights=weights, k=1)[0]


def random_date_within(days_min, days_max):
    days_ago = random.randint(days_min, days_max)
    return TODAY - timedelta(days=days_ago)


def generate_deals_for_contact(contact_id, products_df, user_ids):
    archetype = pick_archetype()
    cfg = ARCHETYPES[archetype]
    n_deals = random.randint(*cfg["n_deals"])

    rows = []
    # La compra MAS RECIENTE ancla la Recency del arquetipo.
    # Las anteriores se distribuyen hacia atrás en el tiempo.
    most_recent = random_date_within(*cfg["recency_days"])

    for i in range(n_deals):
        # cada compra anterior está entre 20 y 90 dias antes de la anterior
        closed_at = most_recent - timedelta(days=sum(
            random.randint(20, 90) for _ in range(i)
        ))
        if closed_at > TODAY:
            closed_at = TODAY - timedelta(days=1)

        product = products_df.sample(1).iloc[0]
        mult = random.uniform(*cfg["amount_mult"])
        amount = round(float(product["price"]) * mult, 2)

        created_at = closed_at - timedelta(days=random.randint(5, 45))
        expected_close_date = closed_at + timedelta(days=random.randint(-5, 5))

        rows.append({
            "contact_id": contact_id,
            "product_id": int(product["product_id"]),
            "owner_id": random.choice(user_ids) if user_ids else None,
            "amount": amount,
            "stage": WON_STAGE,
            "expected_close_date": expected_close_date.date(),
            "created_at": created_at,
            "closed_at": closed_at,
            "archetype": archetype,  # solo informativo, no se carga a Postgres
        })
    return rows


def main():
    print("Conectando a Postgres para traer contactos, productos y usuarios...")
    contact_ids, products_df, user_ids = fetch_reference_data()
    print(f"Contactos: {len(contact_ids)} | Productos activos: {len(products_df)} | Usuarios: {len(user_ids)}")

    all_rows = []
    for contact_id in contact_ids:
        all_rows.extend(generate_deals_for_contact(contact_id, products_df, user_ids))

    df = pd.DataFrame(all_rows)

    os.makedirs("data", exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nGenerados {len(df)} deals históricos -> {OUTPUT_PATH}")
    print("\nDistribución por arquetipo:")
    print(df["archetype"].value_counts())


if __name__ == "__main__":
    main()
