import random
import pandas as pd
from faker import Faker
 
fake = Faker("es_ES")
 
activity_types = [
    "Page View",
    "Form Submit",
    "File Download",
    "Video Watch",
    "Chat Started",
    "Pricing Page Visit",
    "Signup",
    "Login"
]
 
pages = [
    "/",
    "/precios",
    "/productos",
    "/blog",
    "/demo",
    "/contacto",
    "/casos-de-exito",
    "/nosotros",
    "/recursos",
    "/webinar"
]
 
devices = [
    "Desktop",
    "Mobile",
    "Tablet"
]
 
sources = [
    "Organic Search",
    "Google Ads",
    "Facebook Ads",
    "LinkedIn",
    "Email Marketing",
    "Referral",
    "Direct",
    "Webinar",
    "Event",
    "Partner"
]
 
 
def generate_activities(num_activities, contacts_df):
 
    activities = []
 
    for activity_id in range(1, num_activities + 1):
 
        contact = contacts_df.sample(1).iloc[0]
 
        activities.append({
 
            "activity_id": activity_id,
 
            "contact_id": contact["contact_id"],
 
            "activity_type": random.choice(activity_types),
 
            "page_url": random.choice(pages),
 
            "device": random.choice(devices),
 
            "source": random.choice(sources),
 
            "activity_timestamp": fake.date_time_between(start_date="-1y", end_date="now"),
 
            "notes": fake.sentence(nb_words=8)
 
        })
 
    return pd.DataFrame(activities)