import random
import pandas as pd
from faker import Faker
 
fake = Faker("es_ES")
 
job_titles = [
    "CEO",
    "Marketing Manager",
    "Sales Manager",
    "Software Engineer",
    "Data Analyst",
    "IT Manager",
    "HR Manager",
    "Operations Manager",
    "CRM Specialist",
    "Business Analyst"
]
 
lead_statuses = [
    "New",
    "Contacted",
    "Qualified",
    "Opportunity",
    "Customer"
]
 
# IDs 1-10, coinciden con los 10 lead_sources insertados en seed.sql
NUM_LEAD_SOURCES = 10
 
 
def generate_contacts(num_contacts, companies_df):
 
    contacts = []
 
    for contact_id in range(1, num_contacts + 1):
 
        company = companies_df.sample(1).iloc[0]
 
        first_name = fake.first_name()
        last_name = fake.last_name()
 
        # Dominio de la empresa
        domain = company["website"]
 
        if domain.startswith("https://"):
            domain = domain.replace("https://", "")
        elif domain.startswith("http://"):
            domain = domain.replace("http://", "")
 
        email = f"{first_name.lower()}.{last_name.lower()}@{domain}"
 
        contacts.append({
 
            "contact_id": contact_id,
 
            "company_id": company["company_id"],
 
            "source_id": random.randint(1, NUM_LEAD_SOURCES),
 
            "first_name": first_name,
 
            "last_name": last_name,
 
            "email": email,
 
            "phone": fake.phone_number(),
 
            "job_title": random.choice(job_titles),
 
            "lead_status": random.choice(lead_statuses),
 
            "lead_score": random.randint(0, 100)
 
        })
 
    return pd.DataFrame(contacts)