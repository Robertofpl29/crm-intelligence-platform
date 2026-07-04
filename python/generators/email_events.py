import random
import pandas as pd
from faker import Faker
 
fake = Faker("es_ES")
 
event_types = [
    "email_sent",
    "email_open",
    "email_click",
    "email_bounce",
    "unsubscribe",
    "purchase"
]
 
# IDs 1-10, coinciden con las 10 campaigns insertadas en seed.sql
NUM_CAMPAIGNS = 10
 
 
def generate_email_events(num_email_events, contacts_df):
 
    events = []
 
    for event_id in range(1, num_email_events + 1):
 
        contact = contacts_df.sample(1).iloc[0]
 
        events.append({
 
            "event_id": event_id,
 
            "contact_id": contact["contact_id"],
 
            "campaign_id": random.randint(1, NUM_CAMPAIGNS),
 
            "event_type": random.choice(event_types),
 
            "event_timestamp": fake.date_time_between(start_date="-1y", end_date="now")
 
        })
 
    return pd.DataFrame(events)