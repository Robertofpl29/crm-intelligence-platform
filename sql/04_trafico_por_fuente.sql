-- Tráfico web por fuente de adquisición
SELECT 
    source,
    COUNT(*) AS total_actividades,
    COUNT(DISTINCT contact_id) AS contactos_unicos
FROM activities
GROUP BY source
ORDER BY total_actividades DESC;
 