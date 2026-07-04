CRM Intelligence Platform

Plataforma de análisis de CRM que simula el ciclo completo de una operación de ventas y marketing: generación de datos, almacenamiento en base de datos relacional, análisis con SQL, y visualización en un dashboard interactivo.

🎯 Objetivo

Automatizar y analizar el ciclo completo de una campaña de marketing y ventas: desde la generación de contactos y empresas, pasando por el seguimiento de actividades y correos, hasta el cierre de negocios (deals) y el reporte final de resultados.

Este proyecto simula un entorno real de CRM con datos sintéticos pero realistas, para practicar y demostrar habilidades en ingeniería de datos, SQL y visualización de negocio.

🏗️ Arquitectura / Stack Tecnológico


Python (pandas, Faker) → generación de datos simulados
PostgreSQL → base de datos relacional
SQL → modelado, carga y queries de segmentación/análisis
Power BI → dashboard interactivo de resultados


📊 Estructura del Proyecto

crm-intelligence-platform/
├── database/
│   ├── schema.sql          # Definición de las 9 tablas
│   ├── seed.sql            # Datos de referencia (users, campaigns, lead_sources)
│   └── README.md
├── python/
│   ├── config.py           # Configuración de volúmenes de datos
│   ├── generate_data.py    # Orquestador de generación de datos
│   ├── load_data.py        # Carga de CSVs a PostgreSQL
│   └── generators/
│       ├── companies.py
│       ├── contacts.py
│       ├── products.py
│       ├── deals.py
│       ├── activities.py
│       └── email_events.py
├── data/                   # CSVs generados (companies, contacts, deals, etc.)
├── dashboards/             # Archivo .pbix de Power BI
├── docs/
│   ├── architecture.md
│   ├── database_design.md
│   └── erd.png
└── images/                 

🗄️ Modelo de Datos

La base de datos está compuesta por 9 tablas relacionadas:

![alt text](image.png)


📈 Dashboard

El dashboard muestra:


Revenue total y deals ganados
Deals por etapa del embudo de ventas
Revenue por vendedor y por mes
Segmentación de contactos por lead status y fuente de adquisición
Score promedio de leads por status


🔍 Queries destacadas

Embudo completo de conversión por contacto (actividad web → email → deal cerrado):

sqlSELECT 
    ct.contact_id,
    ct.first_name || ' ' || ct.last_name AS contacto,
    ct.lead_status,
    COUNT(DISTINCT a.activity_id) AS actividades_web,
    COUNT(DISTINCT ee.event_id) AS eventos_email,
    COUNT(DISTINCT d.deal_id) FILTER (WHERE d.stage = 'Won') AS deals_ganados,
    COALESCE(SUM(d.amount) FILTER (WHERE d.stage = 'Won'), 0) AS revenue_generado
FROM contacts ct
LEFT JOIN activities a ON ct.contact_id = a.contact_id
LEFT JOIN email_events ee ON ct.contact_id = ee.contact_id
LEFT JOIN deals d ON ct.contact_id = d.contact_id
GROUP BY ct.contact_id, contacto, ct.lead_status
ORDER BY revenue_generado DESC;

📌 Aprendizajes 


Diseño de un modelo relacional normalizado para CRM
Generación de datos sintéticos realistas y consistentes con Faker
Automatización de pipeline ETL (Python → PostgreSQL)
Construcción de dashboards interactivos con Power BI
Próximo paso: integrar un workflow real de HubSpot para automatizar el envío de campañas según segmentación


👤 Autor

Roberto Palacios Lara
LinkedIn · GitHub