CREATE TABLE ev_registrations (
    year INT,
    state TEXT,
    ev INT,
    total_registrations INT,
    ev_share NUMERIC(5,2),
    PRIMARY KEY (year, state)
);

CREATE TABLE chargers (
    state TEXT PRIMARY KEY,
    charging_stations INT
);



SELECT 'ev' AS table_name, COUNT(*) FROM ev_registrations
UNION ALL
SELECT 'chargers', COUNT(*) FROM chargers;

