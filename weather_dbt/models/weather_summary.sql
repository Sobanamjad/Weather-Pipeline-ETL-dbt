SELECT 
    DATE(time) AS weather_data,
    AVG(temperature_2m) AS avg_temp,
    MAX(temperature_2m) AS max_temp,
    MIN(temperature_2m) AS min_temp,
    AVG(relative_humidity_2m) AS avg_humidity,
    SUM(precipitation) AS total_rain
FROM
    weather_data
GROUP BY
    DATE(time)
ORDER BY
    weather_data
