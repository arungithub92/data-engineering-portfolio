CREATE TABLE IF NOT EXISTS customers(
 customer_id VARCHAR(20) PRIMARY KEY, customer_name VARCHAR(100) NOT NULL, city VARCHAR(80));
CREATE TABLE IF NOT EXISTS orders(
 order_id VARCHAR(20) PRIMARY KEY, customer_id VARCHAR(20) NOT NULL REFERENCES customers(customer_id),
 order_date DATE NOT NULL, amount NUMERIC(12,2) NOT NULL CHECK(amount>0), status VARCHAR(20) NOT NULL);
CREATE INDEX IF NOT EXISTS idx_orders_customer_date ON orders(customer_id,order_date);
