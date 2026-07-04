Arquitectura del Proyecto

Visión General

CRM Intelligence Platform sigue un flujo de datos de 4 etapas: generación, almacenamiento, análisis y visualización.

┌─────────────┐     ┌──────────────┐     ┌────────────┐     ┌───────────┐
│   Python    │────▶│  PostgreSQL  │────▶│    SQL     │────▶│  Power BI │
│ (generación)│     │ (almacenam.) │     │ (análisis) │     │(visualiz.)│
└─────────────┘     └──────────────┘     └────────────┘     └───────────┘

1. Capa de Generación de Datos (Python)

Se usa Faker y pandas para generar datos sintéticos pero realistas. Cada generador vive en python/generators/ y sigue el mismo patrón:


Recibe un número de registros a generar (definido en config.py)
Cuando aplica, recibe DataFrames de tablas relacionadas (ej. contacts.py recibe companies_df para asignar company_id válidos)
Devuelve un pandas.DataFrame
generate_data.py orquesta el orden de generación y exporta cada uno a CSV en data/


Orden de generación (importante por las dependencias):


companies (sin dependencias)
contacts (depende de companies)
products (sin dependencias)
deals (depende de contacts y products)
activities (depende de contacts)
email_events (depende de contacts)


2. Capa de Almacenamiento (PostgreSQL)

El modelo de datos se divide en dos tipos de tablas:


Tablas de referencia (lead_sources, users, campaigns): datos fijos, pequeños, cargados directamente vía seed.sql. No tiene sentido generarlos aleatoriamente porque representan entidades reales del negocio (el equipo de ventas, los canales, las campañas activas).
Tablas de volumen (companies, contacts, products, deals, activities, email_events): datos generados con Python y cargados a la base vía load_data.py, que usa COPY de PostgreSQL para una carga eficiente de miles de filas.


El esquema (schema.sql) define las relaciones mediante llaves foráneas, con índices en las columnas más consultadas (company_id, contact_id, product_id, etc.) para optimizar los JOINs usados en las queries de análisis.

3. Capa de Análisis (SQL)

Las queries en sql/ responden preguntas de negocio específicas:


Segmentación de leads por calidad (lead_score, lead_status)
Desempeño comercial por vendedor
Efectividad de campañas de email marketing
Atribución de tráfico web por canal
Embudo de conversión de extremo a extremo (actividad → email → deal cerrado)


4. Capa de Visualización (Power BI)

Power BI se conecta directamente a PostgreSQL vía el conector nativo. El modelo de datos en Power BI replica las relaciones del esquema relacional, permitiendo construir visuales interactivos con filtrado cruzado (cross-filtering) entre etapas del embudo, vendedores, y campañas.

Decisiones de Diseño


PostgreSQL sobre otras opciones: motor relacional robusto, gratuito, con excelente soporte para llaves foráneas y agregaciones complejas — ideal para un modelo CRM con múltiples entidades relacionadas.
CSV como capa intermedia: en lugar de insertar directamente desde Python a PostgreSQL, se genera un CSV intermedio. Esto separa la responsabilidad de "generar datos" de "cargar datos", facilita la inspección manual de los datos antes de cargarlos, y permite reutilizar los CSVs para otras herramientas (Excel, notebooks) sin depender de la base.
Seed vs. generación aleatoria: las entidades que representan la "identidad" del negocio (equipo de ventas, canales, campañas) se definen a mano en seed.sql para mantener coherencia narrativa en el portafolio, mientras que las entidades de alto volumen (miles de contactos, deals) se generan con Faker.


Próximos Pasos Técnicos


Migrar la base de datos a un servicio en la nube (ej. Supabase) para permitir conexión remota desde Looker Studio u otros dashboards colaborativos
Automatizar el pipeline completo con un orquestador (ej. Airflow) en lugar de correr los scripts manualmente
Integrar HubSpot API para reemplazar los datos simulados de email_events con datos reales de campañas