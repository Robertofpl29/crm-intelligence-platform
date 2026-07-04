import random
import pandas as pd
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

stages = [
    "Prospecting",
    "Qualified",
    "Proposal",
    "Negotiation",
    "Won",
    "Lost"
]

def generate_deals(num_deals, contacts_df, products_df):
    deals = []

    for deal_id in range(1, num_deals + 1):
        # Extraer un contacto y producto aleatorio
        contact = contacts_df.sample(1).iloc[0]
        product = products_df.sample(1).iloc[0]
        
        # 1. Lógica de fechas coherente: Primero creamos el Deal en el último año
        created_at_dt = fake.date_time_between(
            start_date=datetime.now() - timedelta(days=365),
            end_date=datetime.now()
        )
        
        # 2. La fecha esperada de cierre debe ser DESPUÉS de la creación (ej. hasta 180 días después)
        expected_close_dt = fake.date_between(
            start_date=created_at_dt.date(),
            end_date=created_at_dt.date() + timedelta(days=180)
        )

        deals.append({
            "deal_id": deal_id,
            "contact_id": contact["contact_id"],
            "product_id": product["product_id"],
            "owner_id": random.randint(1, 10),
            "amount": round(product["price"] * random.uniform(0.8, 2.5), 2),
            "stage": random.choice(stages),
            "expected_close_date": expected_close_dt.strftime('%Y-%m-%d'),
            "created_at": created_at_dt.strftime('%Y-%m-%d %H:%M:%S UTC')
        })

    return pd.DataFrame(deals)