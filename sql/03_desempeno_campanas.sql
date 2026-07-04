-- Desempeño de campañas por tipo de evento de email
SELECT 
    c.campaign_name,
    e.event_type,
    COUNT(*) AS total_eventos
FROM email_events e
JOIN campaigns c ON e.campaign_id = c.campaign_id
GROUP BY c.campaign_name, e.event_type
ORDER BY c.campaign_name, total_eventos DESC;
 