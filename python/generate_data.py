from config import *
 
from generators.companies import generate_companies
from generators.contacts import generate_contacts
from generators.products import generate_products
from generators.deals import generate_deals
from generators.activities import generate_activities
from generators.email_events import generate_email_events
 
print("=" * 50)
print("CRM Intelligence Platform - Data Generator")
print("=" * 50)
 
# ==========================================
# Companies
# ==========================================
 
print("\nGenerating companies...")
 
companies = generate_companies(NUM_COMPANIES)
 
companies.to_csv(DATA_DIR / "companies.csv", index=False)
 
print(f"✓ {len(companies)} companies generated")
 
# ==========================================
# Contacts
# ==========================================
 
print("\nGenerating contacts...")
 
contacts = generate_contacts(NUM_CONTACTS, companies)
 
contacts.to_csv(DATA_DIR / "contacts.csv", index=False)
 
print(f"✓ {len(contacts)} contacts generated")
 
# ==========================================
# Products
# ==========================================
 
print("\nGenerating products...")
 
products = generate_products()
 
products.to_csv(DATA_DIR / "products.csv", index=False)
 
print(f"✓ {len(products)} products generated")
 
# ==========================================
# Deals
# ==========================================
 
print("\nGenerating deals...")
 
deals = generate_deals(
    NUM_DEALS,
    contacts,
    products
)
 
deals.to_csv(DATA_DIR / "deals.csv", index=False)
 
print(f"✓ {len(deals)} deals generated")
 
# ==========================================
# Activities
# ==========================================
 
print("\nGenerating activities...")
 
activities = generate_activities(
    NUM_ACTIVITIES,
    contacts
)
 
activities.to_csv(DATA_DIR / "activities.csv", index=False)
 
print(f"✓ {len(activities)} activities generated")
 
# ==========================================
# Email Events
# ==========================================
 
print("\nGenerating email events...")
 
email_events = generate_email_events(
    NUM_EMAIL_EVENTS,
    contacts
)
 
email_events.to_csv(DATA_DIR / "email_events.csv", index=False)
 
print(f"✓ {len(email_events)} email events generated")
 
print("\n" + "=" * 50)
print("✓ Data generation completed successfully!")
print("=" * 50)