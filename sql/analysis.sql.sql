-- Q1. Which states have the most EVs per charging station (2022-2025)?
SELECT e.state,
       SUM(e.ev) AS total_ev,
       c.charging_stations,
       ROUND(SUM(e.ev)::numeric / c.charging_stations, 0) AS evs_per_station
FROM ev_registrations e
JOIN chargers c ON c.state = e.state
WHERE e.year <= 2025
GROUP BY e.state, c.charging_stations
ORDER BY evs_per_station DESC
LIMIT 5;
--================================================================================

-- Q2. What are the top 5 states by EV share in each year?
-- Note: 2026 is a part-year.
WITH ranked AS (
    SELECT year, state, ev_share,
           RANK() OVER (PARTITION BY year ORDER BY ev_share DESC) AS rnk
    FROM ev_registrations
)
SELECT * FROM ranked
WHERE rnk <= 5
ORDER BY year, rnk;
--=========================================================================================
-- Q3. How fast are EV registrations growing each year (2022-2025)?
WITH yearly AS (
    SELECT year, SUM(ev) AS total_ev
    FROM ev_registrations
    WHERE year <= 2025
    GROUP BY year
)
SELECT year, total_ev,
       ROUND(100.0 * (total_ev - LAG(total_ev) OVER (ORDER BY year))
             / LAG(total_ev) OVER (ORDER BY year), 1) AS growth_pct
FROM yearly
ORDER BY year;