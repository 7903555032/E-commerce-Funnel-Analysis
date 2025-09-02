-- This script segments users based on their purchasing frequency.
-- This analysis is crucial for understanding user loyalty and identifying opportunities
-- for targeted marketing campaigns to increase customer lifetime value.

-- Create a CTE to count the number of purchases per user
WITH user_purchase_counts AS (
    SELECT
        user_id,
        COUNT(*) AS purchase_count
    FROM
        events
    WHERE
        event_type = 'purchase'
    GROUP BY
        user_id
)

-- Segment users based on their purchase count
SELECT
    CASE
        WHEN purchase_count = 1 THEN 'One-Time Buyer'
        WHEN purchase_count > 1 THEN 'Repeat Customer'
        ELSE 'Non-Purchaser' -- This category can be excluded if focusing only on buyers
    END AS user_segment,
    COUNT(user_id) AS number_of_users
FROM
    user_purchase_counts
GROUP BY
    user_segment
ORDER BY
    number_of_users DESC;