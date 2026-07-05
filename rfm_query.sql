-- ===========================================================
-- RFM: Recencia, Frecuencia, Monto
-- Basado en deals con stage = 'Closed Won' y closed_at poblado
-- ===========================================================

SELECT
    c.contact_id,
    c.first_name,
    c.last_name,
    comp.company_name,
    (CURRENT_DATE - MAX(d.closed_at)::date) AS recency_days,
    COUNT(d.deal_id) AS frequency,
    ROUND(SUM(d.amount), 2) AS monetary
FROM contacts c
JOIN deals d
    ON c.contact_id = d.contact_id
JOIN companies comp
    ON c.company_id = comp.company_id
WHERE d.stage = 'Closed Won'
  AND d.closed_at IS NOT NULL
GROUP BY c.contact_id, c.first_name, c.last_name, comp.company_name
ORDER BY monetary DESC;
