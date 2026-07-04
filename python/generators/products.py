import random
import pandas as pd

products_catalog = [
    ("CRM Pro", "CRM", 1499),
    ("CRM Enterprise", "CRM", 2999),
    ("Marketing Automation", "Marketing", 999),
    ("Help Desk", "Support", 799),
    ("ERP Enterprise", "ERP", 3999),
    ("Sales Analytics", "Analytics", 1299),
    ("Customer Portal", "Customer Experience", 599),
    ("AI Lead Scoring", "Artificial Intelligence", 1899)
]


def generate_products():

    products = []

    for i, product in enumerate(products_catalog, start=1):

        products.append({

            "product_id": i,

            "product_name": product[0],

            "category": product[1],

            "description": f"{product[0]} solution",

            "price": product[2],

            "is_active": True

        })

    return pd.DataFrame(products)
