-- Deals ganados vs perdidos por vendedor
SELECT 
    u.first_name || ' ' || u.last_name AS vendedor,
    d.stage,
    COUNT(*) AS total_deals,
    SUM(d.amount) AS monto_total
FROM deals d
JOIN users u ON d.owner_id = u.user_id
WHERE d.stage IN ('Won', 'Lost')
GROUP BY vendedor, d.stage
ORDER BY vendedor, d.stage;
 