# Database Design

## Proyecto

CRM Intelligence Platform

## Objetivo

Diseñar una base de datos para soportar un sistema de CRM y automatización de campañas de marketing.

---

## Entidades principales

### 1. Companies

Representa las empresas que son clientes potenciales.

### 2. Contacts

Representa las personas que pertenecen a una empresa.

### 3. Products

Productos ofrecidos por TechNova Solutions.

### 4. Deals

Oportunidades comerciales generadas por los contactos.

### 5. Campaigns

Campañas de marketing.

### 6. Activities

Interacciones de los contactos con la empresa.

### 7. Email Events

Registro de envíos, aperturas y clics de emails.

---

## Relaciones

- Una empresa tiene muchos contactos.
- Un contacto pertenece a una empresa.
- Un contacto puede tener muchos deals.
- Un contacto puede realizar muchas actividades.
- Un contacto puede recibir muchas campañas.
