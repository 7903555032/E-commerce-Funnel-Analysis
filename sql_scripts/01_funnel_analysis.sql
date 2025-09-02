-- This script calculates the number of unique users at each stage of the purchase funnel.
-- This demonstrates the ability to analyze product event data to derive core growth metrics.

-- Step 1: Count unique users who viewed a product
WITH funnel_stages AS (
    SELECT
        'view' AS stage,
        COUNT(DISTINCT user_id) AS user_count
    FROM
        events
    WHERE
        event_type = 'view'

    UNION ALL

    -- Step 2: Count unique users who added a product to their cart
    SELECT
        'cart' AS stage,
        COUNT(DISTINCT user_id) AS user_count
    FROM
        events
    WHERE
        event_type = 'cart'

    UNION ALL

    -- Step 3: Count unique users who made a purchase
    SELECT
        'purchase' AS stage,
        COUNT(DISTINCT user_id) AS user_count
    FROM
        events
    WHERE
        event_type = 'purchase'
)

-- Final result showing users at each stage
SELECT
    stage,
    user_count
FROM
    funnel_stages;

-- The output of this query is used to calculate conversion rates and identify drop-off points.
-- For example: (cart_users / view_users) * 100 = view-to-cart conversion rate.