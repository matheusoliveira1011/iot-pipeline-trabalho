CREATE OR REPLACE VIEW avg_temp_por_dispositivo AS
SELECT device_id, AVG(temperature) AS avg_temp
FROM temperature_readings
GROUP BY device_id;

CREATE OR REPLACE VIEW temp_max_min_por_dia AS
SELECT DATE(timestamp) as dia,
       MAX(temperature) as temp_max,
       MIN(temperature) as temp_min
FROM temperature_readings
GROUP BY DATE(timestamp);

CREATE OR REPLACE VIEW leituras_por_hora AS
SELECT DATE_TRUNC('hour', timestamp) as hora,
       COUNT(*) as total_leituras
FROM temperature_readings
GROUP BY hora
ORDER BY hora;