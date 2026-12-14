SELECT
    DATE(time) AS weather_date,
    SUM(precipitation) AS daily_rain,
    AVG(relative_humidity_2m) AS avg_humidity,
    CASE
        WHEN SUM(precipitation) > 5 THEN 'Heavy Rain'
        WHEN SUM(precipitation) > 1 THEN 'Moderate Rain'
        WHEN SUM(precipitation) > 0 THEN 'Light Rain'
        ELSE 'No Rain'
    END AS rain_category
FROM
    weather_data
GROUP BY
    DATE(time)
ORDER BY
    weather_date