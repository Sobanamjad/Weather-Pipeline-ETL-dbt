SELECT
    DATE_TRUNC('week', time) AS week_start,
    AVG(temperature_2m) AS avg_temp,
    MAX(temperature_2m) AS max_temp,
    MIN(temperature_2m) AS min_temp,
    SUM(precipitation) AS total_rain,
    AVG(relative_humidity_2m) AS avg_humidity
FROM
    weather_data
GROUP BY
    DATE_TRUNC('week', time)
ORDER BY
    week_start