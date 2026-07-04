import os
import requests
from google.cloud import bigquery
from dotenv import load_dotenv
 
load_dotenv()
 
# 1. Configuración de Credenciales (via variables de entorno)
HUBSPOT_API_TOKEN = os.getenv("HUBSPOT_API_TOKEN")
PROJECT_ID = os.getenv("GCP_PROJECT_ID")
DATASET_ID = os.getenv("BQ_DATASET_ID", "marketing_campaigns")
TABLE_ID = os.getenv("BQ_TABLE_ID", "contacts")
 
def extract_hubspot_contacts():
    """Extrae contactos desde la API de HubSpot"""
    print("Iniciando extracción de datos desde HubSpot API...")
    url = "https://api.hubapi.com/crm/v3/objects/contacts"
    headers = {
        "Authorization": f"Bearer {HUBSPOT_API_TOKEN}",
        "Content-Type": "application/json"
    }
    params = {
        "limit": 100,
        "properties": "firstname,lastname,email,phone,hs_lifecyclestage"
    }
 
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get("results", [])
    except Exception as e:
        print(f"Error al conectar con HubSpot: {e}")
        return []
 
def load_to_bigquery(contacts_data):
    """Limpia y carga los datos extraídos en Google BigQuery"""
    if not contacts_data:
        print("No hay datos para cargar.")
        return
 
    client = bigquery.Client(project=PROJECT_ID)
    table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"
 
    # Transformar el formato de HubSpot al esquema de nuestra BD
    rows_to_insert = []
    for item in contacts_data:
        props = item.get("properties", {})
        rows_to_insert.append({
            "contact_id": int(item.get("id")),
            "first_name": props.get("firstname"),
            "last_name": props.get("lastname"),
            "email": props.get("email"),
            "phone": props.get("phone"),
            "lifecycle_stage": props.get("hs_lifecyclestage")
        })
 
    print(f"Cargando {len(rows_to_insert)} registros en BigQuery ({table_ref})...")
    errors = client.insert_rows_json(table_ref, rows_to_insert)
 
    if errors == []:
        print("¡Pipeline ETL ejecutado con éxito! Datos guardados.")
    else:
        print(f"Surgieron errores al insertar filas: {errors}")
 
if __name__ == "__main__":
    # Ejecutar el flujo completo de automatización (ETL)
    hubspot_data = extract_hubspot_contacts()
    if hubspot_data:
        load_to_bigquery(hubspot_data)