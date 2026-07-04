from faker import Faker
import random
import pandas as pd

fake = Faker("es_ES")

industries = [
    "Technology",
    "Finance",
    "Healthcare",
    "Education",
    "Retail",
    "Logistics",
    "Manufacturing",
    "Marketing",
    "Energy",
    "Insurance"
]

countries = [
    "Peru",
    "Chile",
    "Colombia",
    "Mexico",
    "Argentina"
]


def generate_companies(n):

    companies = []

    for i in range(1, n + 1):

        companies.append({

            "company_id": i,

            "company_name": fake.company(),

            "industry": random.choice(industries),

            "country": random.choice(countries),

            "city": fake.city(),

            "website": fake.domain_name(),

            "employees": random.randint(20, 1500)

        })

    return pd.DataFrame(companies)