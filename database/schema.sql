
PRAGMA foreign_keys = ON;

-- CUSTOMERS

CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL
);


-- PRODUCTS

CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    original_price DECIMAL(6, 2) NOT NULL,
    current_price DECIMAL(6, 2) NOT NULL
);


-- PERSONALITIES

CREATE TABLE IF NOT EXISTS personalities (
    personality_id INTEGER PRIMARY KEY,
    personality_name TEXT NOT NULL UNIQUE
);


CREATE TABLE IF NOT EXISTS customer_personalities (
    customer_id INTEGER NOT NULL,
    personality_id INTEGER NOT NULL,

    PRIMARY KEY (customer_id, personality_id),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    FOREIGN KEY (personality_id)
        REFERENCES personalities(personality_id)
);


-- CONDITION TYPES

CREATE TABLE IF NOT EXISTS condition_types (
    condition_type_id INTEGER PRIMARY KEY,
    type_name TEXT NOT NULL UNIQUE,
    description TEXT
);


-- CONDITIONS

CREATE TABLE IF NOT EXISTS conditions (
    condition_id INTEGER PRIMARY KEY,
    condition_type_id INTEGER NOT NULL,
    scope TEXT NOT NULL
        CHECK (scope IN ('product', 'market', 'customer')),
    is_active BOOLEAN NOT NULL DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (condition_type_id)
        REFERENCES condition_types(condition_type_id)
);


-- CONDITION TARGETS

CREATE TABLE IF NOT EXISTS condition_targets (
    target_id INTEGER PRIMARY KEY,
    condition_id INTEGER NOT NULL,

    target_type TEXT NOT NULL
        CHECK (target_type IN ('product', 'market', 'customer')),

    product_id INTEGER,
    customer_id INTEGER,

    FOREIGN KEY (condition_id)
        REFERENCES conditions(condition_id)
        ON DELETE CASCADE,

    FOREIGN KEY (product_id)
        REFERENCES products(product_id),

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CHECK (
        (target_type = 'product'
            AND product_id IS NOT NULL
            AND customer_id IS NULL)
        OR
        (target_type = 'customer'
            AND customer_id IS NOT NULL
            AND product_id IS NULL)
        OR
        (target_type = 'market'
            AND product_id IS NULL
            AND customer_id IS NULL)
    )
);


-- CONDITION PARAMETERS

CREATE TABLE IF NOT EXISTS condition_parameters (
    parameter_id INTEGER PRIMARY KEY,
    condition_id INTEGER NOT NULL,
    parameter_name TEXT NOT NULL,
    parameter_value TEXT NOT NULL,
    value_type TEXT NOT NULL,

    FOREIGN KEY (condition_id)
        REFERENCES conditions(condition_id)
        ON DELETE CASCADE,

    UNIQUE (condition_id, parameter_name)
);


-- INITIAL CONDITION TYPES

INSERT OR IGNORE INTO condition_types
(type_name, description)
VALUES
    ('discount', 'Reduces product prices'),
    ('bogo', 'Buy one or more products and receive free products'),
    ('event', 'Market-wide promotional events'),
    ('membership', 'Benefits for eligible customers');


-- INDEXES

CREATE INDEX IF NOT EXISTS idx_condition_active
ON conditions(is_active);

CREATE INDEX IF NOT EXISTS idx_condition_targets_condition
ON condition_targets(condition_id);

CREATE INDEX IF NOT EXISTS idx_condition_parameters_condition
ON condition_parameters(condition_id);
