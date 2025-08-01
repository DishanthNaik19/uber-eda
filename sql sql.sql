SELECT COUNT(*) AS total_requests
FROM uber_data;

SELECT pickup_point, COUNT(*) AS total_requests
FROM uber_data
GROUP BY pickup_point;

SELECT status, COUNT(*) AS count
FROM uber_data
GROUP BY status;

SELECT request_hour, COUNT(*) AS request_count
FROM uber_data
GROUP BY request_hour
ORDER BY request_count DESC;

SELECT pickup_point, status, COUNT(*) AS count
FROM uber_data
GROUP BY pickup_point, status
ORDER BY pickup_point, count DESC;

-- Total demand by hour
SELECT request_hour,
       COUNT(*) AS total_requests,
       SUM(CASE WHEN status = 'Trip Completed' THEN 1 ELSE 0 END) AS completed_requests,
       COUNT(*) - SUM(CASE WHEN status = 'Trip Completed' THEN 1 ELSE 0 END) AS demand_supply_gap
FROM uber_data
GROUP BY request_hour
ORDER BY request_hour;


SELECT request_hour, COUNT(*) AS cancelled_count
FROM uber_data
WHERE status = 'Cancelled'
GROUP BY request_hour
ORDER BY cancelled_count DESC;

SELECT request_hour, COUNT(*) AS no_car_count
FROM uber_data
WHERE status = 'No Cars Available'
GROUP BY request_hour
ORDER BY no_car_count DESC;

SELECT driver_id, COUNT(*) AS cancellations
FROM uber_data
WHERE status = 'Cancelled'
GROUP BY driver_id
ORDER BY cancellations DESC
LIMIT 10;


SELECT pickup_point,
       COUNT(*) AS total_requests,
       SUM(CASE WHEN status = 'Trip Completed' THEN 1 ELSE 0 END) AS completed,
       ROUND(SUM(CASE WHEN status = 'Trip Completed' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS completion_rate
FROM uber_data
GROUP BY pickup_point;
