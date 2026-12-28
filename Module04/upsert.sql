INSERT INTO reading(sensor_id, ts, value, interval_s)
VALUES (?,?,?,?)
ON CONFLICT(sensor_id, ts) DO UPDATE SET value = excluded.value, interval_s=excluded.interval_s
WHERE reading.value <> excluded.value OR reading.interval_s <> excluded.interval_s;


