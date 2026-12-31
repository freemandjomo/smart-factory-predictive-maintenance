-- Hier sind einige Business Abfragen

-- 1. Gesamtüberblick und Ausfallrate
SELECT
    COUNT(*) AS total_rows,
    SUM("Machine failure") AS total_failures,
    ROUND(100.0 * AVG("Machine failure"), 2) AS failure_rate_pct -- hier berechne ich die Ausfallrate --
FROM machine_data;

-- 2. Ausfallrate nach Produkttyp (L = Low, M = Medium, H = High)
SELECT
    Type,
    COUNT(*) AS total_machines,
    SUM("Machine failure") AS failures,
    ROUND(100.0 * AVG("Machine failure"), 2) AS failure_rate_pct
FROM machine_data
GROUP BY Type     -- berechnete Ausfallrate wird hier nach dem Producttyp gruppiert --
ORDER BY failure_rate_pct DESC;


-- 3. Häufigkeit der einzelnen Fehlerarten
SELECT
    SUM(TWF) AS tool_wear_failure,
    SUM(HDF) AS heat_dissipation_failure,
    SUM(PWF) AS power_failure,
    SUM(OSF) AS overstrain_failure,
    SUM(RNF) AS random_failure
FROM machine_data;

-- 4. Durchschnittliche Sensorwerte: Normalbetrieb (0) vs. Ausfall (1)
SELECT
    "Machine failure",
    ROUND(AVG("Air temperature [K]"), 2) AS avg_air_temp,  -- Durschnitt wird berechnet, dann gerundet
    ROUND(AVG("Process temperature [K]"), 2) AS avg_process_temp,
    ROUND(AVG("Rotational speed [rpm]"), 1) AS avg_rpm,
    ROUND(AVG("Torque [Nm]"), 2) AS avg_torque,
    ROUND(AVG("Tool wear [min]"), 1) AS avg_tool_wear
FROM machine_data
GROUP BY "Machine failure";

-- 5. Ausfallrate nach Werkzeugverschleiß-Stufe
SELECT
    CASE
        WHEN "Tool wear [min]" < 100 THEN '1_niedrig (< 100 min)' -- Wenn Werkzeugverschleiß Stufe kleiner ist als 100 dann wird Ausfallrate als niedrig eingestuft sonst als mittel eingestuft --
        WHEN "Tool wear [min]" < 200 THEN '2_mittel (100-199 min)'
        ELSE '3_hoch (>= 200 min)'
    END AS wear_category,
    COUNT(*) AS total_machines,
    SUM("Machine failure") AS failures,
    ROUND(100.0 * AVG("Machine failure"), 2) AS failure_rate_pct
FROM machine_data
GROUP BY wear_category -- nach Werkzeugverschleiß gruppieren. --
ORDER BY wear_category;

