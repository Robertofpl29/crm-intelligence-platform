-- Revenue ganado por industria de la empresa
SELECT 
    co.industry,
    COUNT(d.deal_id) AS deals_ganados,
    SUM(d.amount) AS revenue_total
FROM deals d
JOIN contacts ct ON d.contact_id = ct.contact_id
JOIN companies co ON ct.company_id = co.company_id
WHERE d.stage = 'Won'
GROUP BY co.industry
ORDER BY revenue_total DESC;
 