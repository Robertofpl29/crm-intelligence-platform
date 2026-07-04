from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_DIR.mkdir(exist_ok=True)

NUM_COMPANIES = 20
NUM_CONTACTS = 500
NUM_DEALS = 1500
NUM_ACTIVITIES = 8000
NUM_EMAIL_EVENTS = 20000
