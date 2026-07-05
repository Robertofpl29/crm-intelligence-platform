-- ===========================================================
-- CRM ML Segmentation - Schema Extension
-- Agregar closed_at a deals para poder calcular Recency real
-- (expected_close_date es una fecha planificada, no la real)
-- ===========================================================

ALTER TABLE deals
    ADD COLUMN closed_at TIMESTAMP;

-- Índice para acelerar el query de RFM (filtra por stage y ordena por fecha)
CREATE INDEX idx_deals_closed_at
    ON deals(closed_at);

-- Nota: los deals ya existentes en el CRM 
-- probablemente tengan stage != 'Closed Won' en su mayoría, o no tengan
-- closed_at. Eso es correcto: closed_at solo se llena para deals ganados.
-- El generador (extend_deals_data.py) va a insertar nuevos deals ya
-- cerrados y ganados, con closed_at poblado, para dar historial real.

-- Tabla donde se guardará el resultado del modelo
CREATE TABLE customer_segments (
    contact_id INTEGER PRIMARY KEY REFERENCES contacts(contact_id),
    recency_days INTEGER NOT NULL,
    frequency INTEGER NOT NULL,
    monetary NUMERIC(12,2) NOT NULL,
    cluster INTEGER NOT NULL,
    segment_label VARCHAR(50) NOT NULL,
    pca_x NUMERIC(10,4),
    pca_y NUMERIC(10,4),
    computed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
