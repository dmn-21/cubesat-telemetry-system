CREATE TABLE IF NOT EXISTS satellite_data (
    id SERIAL PRIMARY KEY,
    temperature INT,
    battery INT,
    altitude INT,
    velocity INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);