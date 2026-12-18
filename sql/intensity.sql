WITH annual AS (
 SELECT company, year, scope1, market, location, scope3, revenue,
        scope1 * 1000000.0 / NULLIF(revenue,0) AS direct,
        (scope1 + market) * 1000000.0 / NULLIF(revenue,0) AS combined
 FROM carbon JOIN finance USING(company,year)
)
SELECT *, scope1 - lag(scope1) OVER (PARTITION BY company ORDER BY year) AS delta
FROM annual ORDER BY company,year;
