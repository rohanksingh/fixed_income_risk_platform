CREATE TABLE IF NOT EXISTS bond_analytics (
    id SERIAL PRIMARY KEY,
    bond_id VARCHAR(50),
    price NUMERIC,
    macaulay_duration NUMERIC,
    modified_duration NUMERIC,
    convexity NUMERIC,
    dv01 NUMERIC,
    benchmark_yield NUMERIC,
    spread NUMERIC,
    price_up_100bps NUMERIC,
    price_down_100bps NUMERIC,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);