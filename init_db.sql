CREATE TABLE IF NOT EXISTS products (
    product_id   SERIAL PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    product_description TEXT,
    count_left   INTEGER NOT NULL DEFAULT 0,
    create_time  TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    update_time  TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE OR REPLACE FUNCTION update_update_time()
RETURNS TRIGGER AS $$
BEGIN
    NEW.update_time = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER set_update_time
BEFORE UPDATE ON products
FOR EACH ROW
EXECUTE FUNCTION update_update_time();

-- Seed data
INSERT INTO products (product_name, product_description, count_left) VALUES
    ('Laptop Pro 15', 'High-performance laptop with 15-inch display, 16GB RAM and 512GB SSD', 10),
    ('Wireless Mouse', 'Ergonomic wireless mouse with long battery life', 50),
    ('Mechanical Keyboard', 'Compact mechanical keyboard with RGB backlight', 25),
    ('USB-C Hub', '7-in-1 USB-C hub with HDMI, USB 3.0 and SD card reader', 40),
    ('Monitor 27"', '4K IPS monitor 27 inch with HDR support', 8);
