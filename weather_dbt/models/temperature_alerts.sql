SELECT
    time,
    temperature_2m,
    relative_humidity_2m,
    precipitation,
    wind_speed_10m,
    CASE
        WHEN temperature_2m > 35 THEN 'High Temp Alert'
        WHEN temperature_2m < 5 THEN 'Low Temp Alert'
        ELSE 'Normal'
    END AS alert_type
FROM
    weather_data
WHERE
    temperature_2m > 35 OR temperature_2m < 5
ORDER BY
    time DESC