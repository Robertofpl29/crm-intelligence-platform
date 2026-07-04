-- ===========================================================
-- CRM Intelligence Platform
-- PostgreSQL Schema
-- Author: Roberto Palacios Lara
-- Version: 1.0
-- ===========================================================

-- ===========================================================
-- TABLE: lead_sources
-- ===========================================================

CREATE TABLE lead_sources (
    source_id SERIAL PRIMARY KEY,
    source_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

-- ===========================================================
-- TABLE: users
-- ===========================================================

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    department VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================================
-- TABLE: companies
-- ===========================================================

CREATE TABLE companies (
    company_id SERIAL PRIMARY KEY,
    company_name VARCHAR(150) NOT NULL,
    industry VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    city VARCHAR(100),
    website VARCHAR(255) UNIQUE,
    employees INTEGER CHECK (employees >= 0),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================================
-- TABLE: contacts
-- ===========================================================

CREATE TABLE contacts (
    contact_id SERIAL PRIMARY KEY,

    company_id INTEGER NOT NULL,

    source_id INTEGER,

    first_name VARCHAR(100) NOT NULL,

    last_name VARCHAR(100) NOT NULL,

    email VARCHAR(150) UNIQUE NOT NULL,

    phone VARCHAR(30),

    job_title VARCHAR(100),

    lead_status VARCHAR(30) DEFAULT 'New',

    lead_score INTEGER DEFAULT 0 CHECK (lead_score BETWEEN 0 AND 100),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_contacts_company
        FOREIGN KEY(company_id)
        REFERENCES companies(company_id),

    CONSTRAINT fk_contacts_source
        FOREIGN KEY(source_id)
        REFERENCES lead_sources(source_id)
);

-- ===========================================================
-- TABLE: products
-- ===========================================================

CREATE TABLE products (

    product_id SERIAL PRIMARY KEY,

    product_name VARCHAR(150) NOT NULL,

    category VARCHAR(100),

    description TEXT,

    price NUMERIC(10,2) NOT NULL CHECK(price >= 0),

    is_active BOOLEAN DEFAULT TRUE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================================
-- TABLE: campaigns
-- ===========================================================

CREATE TABLE campaigns (

    campaign_id SERIAL PRIMARY KEY,

    campaign_name VARCHAR(150) NOT NULL,

    channel VARCHAR(50) NOT NULL,

    status VARCHAR(30) DEFAULT 'Draft',

    budget NUMERIC(12,2) DEFAULT 0,

    start_date DATE,

    end_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ===========================================================
-- TABLE: deals
-- ===========================================================

CREATE TABLE deals (

    deal_id SERIAL PRIMARY KEY,

    contact_id INTEGER NOT NULL,

    product_id INTEGER NOT NULL,

    owner_id INTEGER,

    amount NUMERIC(12,2) NOT NULL CHECK(amount >= 0),

    stage VARCHAR(30) DEFAULT 'Prospecting',

    expected_close_date DATE,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_deals_contact
        FOREIGN KEY(contact_id)
        REFERENCES contacts(contact_id),

    CONSTRAINT fk_deals_product
        FOREIGN KEY(product_id)
        REFERENCES products(product_id),

    CONSTRAINT fk_deals_owner
        FOREIGN KEY(owner_id)
        REFERENCES users(user_id)
);

-- ===========================================================
-- TABLE: activities
-- ===========================================================

CREATE TABLE activities (

    activity_id SERIAL PRIMARY KEY,

    contact_id INTEGER NOT NULL,

    activity_type VARCHAR(50) NOT NULL,

    page_url VARCHAR(255),

    device VARCHAR(30),

    source VARCHAR(50),

    activity_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    notes TEXT,

    CONSTRAINT fk_activities_contact
        FOREIGN KEY(contact_id)
        REFERENCES contacts(contact_id)
);

-- ===========================================================
-- TABLE: email_events
-- ===========================================================

CREATE TABLE email_events (

    event_id SERIAL PRIMARY KEY,

    contact_id INTEGER NOT NULL,

    campaign_id INTEGER NOT NULL,

    event_type VARCHAR(30) NOT NULL,

    event_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_email_contact
        FOREIGN KEY(contact_id)
        REFERENCES contacts(contact_id),

    CONSTRAINT fk_email_campaign
        FOREIGN KEY(campaign_id)
        REFERENCES campaigns(campaign_id)
);

-- ===========================================================
-- INDEXES
-- ===========================================================

CREATE INDEX idx_contacts_company
ON contacts(company_id);

CREATE INDEX idx_contacts_source
ON contacts(source_id);

CREATE INDEX idx_deals_contact
ON deals(contact_id);

CREATE INDEX idx_deals_product
ON deals(product_id);

CREATE INDEX idx_email_events_contact
ON email_events(contact_id);

CREATE INDEX idx_email_events_campaign
ON email_events(campaign_id);

CREATE INDEX idx_activities_contact
ON activities(contact_id);

CREATE INDEX idx_campaign_channel
ON campaigns(channel);