-- Staging layer: clean and standardize customer data
SELECT
    customer_id,
    first_name,
    last_name,
    first_name || ' ' || last_name AS full_name,
    title,
    suffix,
    email,
    gender,
    phone,
    street_address,
    city,
    state,
    postal_code,
    latitude,
    longitude,
    date_added
FROM {{ source('public', 'customers') }}