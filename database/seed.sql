-- ===========================================================
-- CRM Intelligence Platform
-- Seed Data
-- ===========================================================
 
-- ===========================================================
-- LEAD SOURCES
-- ===========================================================
 
INSERT INTO lead_sources (source_name, description) VALUES
('Organic Search','Google Organic'),
('Google Ads','Google Paid Campaigns'),
('Facebook Ads','Facebook Paid Campaigns'),
('LinkedIn','LinkedIn Campaigns'),
('Email Marketing','Marketing Emails'),
('Referral','Customer Referral'),
('Direct','Direct Website Visit'),
('Webinar','Webinar Registration'),
('Event','Corporate Event'),
('Partner','Business Partner');
 
-- ===========================================================
-- USERS
-- ===========================================================
 
INSERT INTO users (first_name,last_name,email,department) VALUES
('Roberto','Lara','roberto@technova.com','Sales'),
('Ana','Torres','ana@technova.com','Sales'),
('Luis','Mendoza','luis@technova.com','Sales'),
('Camila','Rojas','camila@technova.com','Marketing'),
('Jorge','Paredes','jorge@technova.com','Marketing'),
('Lucia','Garcia','lucia@technova.com','Customer Success'),
('Carlos','Diaz','carlos@technova.com','Sales'),
('Valeria','Silva','valeria@technova.com','Marketing'),
('Miguel','Castro','miguel@technova.com','Sales'),
('Andrea','Flores','andrea@technova.com','Customer Success');
 
-- ===========================================================
-- CAMPAIGNS
-- ===========================================================
 
INSERT INTO campaigns
(campaign_name,channel,status,budget,start_date,end_date)
VALUES
('Welcome Series','Email','Active',1500,'2026-01-01','2026-12-31'),
('Black Friday 2026','Email','Planned',5000,'2026-11-20','2026-11-30'),
('LinkedIn Lead Gen','LinkedIn','Active',3500,'2026-03-01','2026-06-30'),
('Google Search CRM','Google Ads','Active',4200,'2026-02-01','2026-12-31'),
('Customer Webinar','Email','Completed',1200,'2026-04-10','2026-04-20'),
('Summer Campaign','Facebook','Completed',2800,'2026-01-15','2026-02-28'),
('Product Launch AI','Email','Planned',6000,'2026-08-01','2026-09-15'),
('Referral Program','Email','Active',900,'2026-01-01','2026-12-31'),
('Free Demo','Website','Active',2100,'2026-02-15','2026-12-31'),
('Newsletter','Email','Active',500,'2026-01-01','2026-12-31');
 
-- ===========================================================
-- NOTA: companies y products ya NO se insertan aqui.
-- Se generan con Python (generate_data.py) y se cargan
-- desde companies.csv y products.csv despues de correr este seed.
-- ===========================================================