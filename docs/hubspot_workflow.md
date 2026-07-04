Workflow de Automatización de Marketing — HubSpot

Objetivo

Automatizar el journey de un contacto desde que ingresa como lead nuevo hasta su conversión en cliente, usando segmentación por comportamiento y lead score.

Diagrama del Workflow

                    ┌─────────────────────────┐
                    │  TRIGGER: Nuevo contacto │
                    │   lead_status = "New"    │
                    └────────────┬────────────┘
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │   Email 1: Bienvenida    │
                    │  "Gracias por tu interés"│
                    └────────────┬────────────┘
                                 │
                         Esperar 2 días
                                 │
                                 ▼
                    ┌─────────────────────────┐
                    │  ¿Abrió el Email 1?      │
                    └──────┬───────────┬───────┘
                           │ Sí        │ No
                           ▼           ▼
              ┌─────────────────┐  ┌──────────────────────┐
              │ Email 2A:       │  │ Email 2B:             │
              │ Caso de éxito + │  │ Re-enganche con       │
              │ Demo gratuita   │  │ asunto distinto       │
              └────────┬────────┘  └──────────┬────────────┘
                       │                       │
                       │              Esperar 3 días
                       │                       │
                       │                       ▼
                       │            ┌─────────────────────┐
                       │            │ ¿Abrió el Email 2B?  │
                       │            └────┬────────────┬────┘
                       │                 │ Sí         │ No
                       │                 ▼            ▼
                       │      (vuelve al flujo   ┌───────────────┐
                       │       principal)        │ Mover a lista │
                       │                         │ "Nutrición    │
                       │                         │  largo plazo" │
                       │                         │ (fin flujo)   │
                       │                         └───────────────┘
                       ▼
          ┌─────────────────────────────┐
          │  Actualizar lead_score +20   │
          │  Cambiar lead_status a       │
          │  "Contacted"                 │
          └──────────────┬───────────────┘
                          │
                          ▼
          ┌─────────────────────────────┐
          │  ¿lead_score >= 70?          │
          └──────┬───────────────┬───────┘
                 │ Sí            │ No
                 ▼               ▼
    ┌─────────────────────┐  ┌──────────────────────┐
    │ Notificar a vendedor │  │ Email 3: Contenido    │
    │ asignado (owner_id)  │  │ educativo adicional   │
    │ Cambiar status a     │  │ Mantener en           │
    │ "Qualified"          │  │ nutrición             │
    └──────────┬───────────┘  └──────────┬────────────┘
               │                         │
               ▼                         ▼
    ┌─────────────────────┐   (reevaluar score en
    │  Crear Deal en       │    14 días, volver a
    │  stage "Prospecting" │    evaluar condición)
    └──────────┬───────────┘
               │
               ▼
    ┌─────────────────────────┐
    │  Deal avanza manualmente │
    │  por el vendedor         │
    │  (Qualified → Proposal →│
    │   Negotiation → Won)     │
    └──────────┬───────────────┘
               │
               ▼
    ┌─────────────────────────┐
    │  Si Deal = "Won":         │
    │  Cambiar lead_status a   │
    │  "Customer"               │
    │  Enviar Email de          │
    │  Onboarding                │
    └───────────────────────────┘

Detalle de cada etapa

1. Trigger de entrada


Condición: lead_status = "New"
Fuente: puede venir de cualquier lead_source (formulario web, evento, referido, etc.)


2. Email de Bienvenida


Asunto sugerido: "¡Gracias por tu interés en [Producto]!"
Contenido: presentación breve de la empresa, qué pueden esperar en los próximos días
Espera: 2 días antes de evaluar la siguiente acción


3. Rama condicional — Apertura de Email 1


Si abrió: se considera "engagement positivo", avanza a contenido de mayor intención (caso de éxito, invitación a demo)
Si no abrió: se reintenta con un asunto distinto (técnica de re-enganche común en email marketing), y si tampoco responde, se mueve a una lista de nutrición de largo plazo en lugar de seguir presionando


4. Actualización de Lead Score


Cada interacción positiva (abrir, hacer clic, agendar demo) suma puntos al lead_score
Al alcanzar cierto umbral (ej. 70+), el contacto se considera "sales-ready"


5. Bifurcación por Score


Score alto (≥70): notificación automática al vendedor asignado (owner_id), el contacto pasa a lead_status = "Qualified", se crea un Deal en etapa "Prospecting"
Score bajo (<70): se mantiene en nutrición con contenido educativo adicional, reevaluando periódicamente


6. Manejo del Deal


A partir de aquí, el seguimiento pasa a ser manual por el vendedor (llamadas, reuniones — registradas como activities), avanzando el Deal por las etapas del embudo hasta Won o Lost


7. Conversión final


Si el Deal llega a Won, el contacto cambia automáticamente a lead_status = "Customer" y se dispara un email de onboarding


Métricas de éxito del workflow

Estas son las métricas que este workflow busca optimizar, y que ya están disponibles en el dashboard de Power BI:


Tasa de apertura del Email de Bienvenida
% de contactos que alcanzan lead_score >= 70
Tiempo promedio de New a Qualified
Tasa de conversión de Qualified a Won


Nota de implementación

Este workflow está documentado como diseño conceptual. Los datos de email_events y lead_score en este proyecto son simulados con Python para representar el comportamiento esperado de un workflow real como este, ya que no se realizó una integración en vivo con la cuenta de HubSpot.
