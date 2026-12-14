SELECT
    EXTRACT(HOUR FROM time) AS hour_of_day,
    AVG(temperature_2m) AS avg_temp,
    AVG(relative_humidity_2m) AS avg_humidity,
    AVG(wind_speed_10m) AS avg_wind_speed,
    COUNT(*) AS total_records
FROM
    weather_data
GROUP BY
    EXTRACT(HOUR FROM time)
ORDER BY
    hour_of_day