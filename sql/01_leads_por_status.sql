-- Leads calientes por status y score promedio
SELECT 
    lead_status,
    COUNT(*) AS total_contactos,
    ROUND(AVG(lead_score), 1) AS score_promedio
FROM contacts
GROUP BY lead_status
ORDER BY score_promedio DESC;
 
 