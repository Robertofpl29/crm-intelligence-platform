-- Embudo completo de conversión por contacto:
-- actividad web -> eventos de email -> deals ganados
SELECT 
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
 