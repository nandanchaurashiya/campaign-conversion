SELECT channel, COUNT(*) AS observations, SUM(subscribed) AS conversions,
       100.0 * SUM(subscribed) / COUNT(*) AS rate
FROM contacts GROUP BY channel ORDER BY rate DESC, channel
