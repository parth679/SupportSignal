-- 1. Create and use the new database
CREATE DATABASE IF NOT EXISTS support_signal_db;
USE support_signal_db;

-- 2. Create the Clients table
CREATE TABLE IF NOT EXISTS clients (
    client_id INT AUTO_INCREMENT PRIMARY KEY,
    client_name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Create the Main Tickets table
CREATE TABLE IF NOT EXISTS tickets (
    internal_ticket_id INT AUTO_INCREMENT PRIMARY KEY,
    client_id INT NOT NULL,
    external_ticket_id VARCHAR(100), 
    source_system VARCHAR(50), 
    customer_name VARCHAR(100),
    subject VARCHAR(255),
    body_text TEXT NOT NULL,
    ticket_status VARCHAR(50) DEFAULT 'Open',
    created_at DATETIME NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients(client_id)
);

-- 4. Create the Analysis Results table
CREATE TABLE IF NOT EXISTS analysis_results (
    result_id INT AUTO_INCREMENT PRIMARY KEY,
    internal_ticket_id INT NOT NULL,
    predicted_category VARCHAR(100),
    priority_level VARCHAR(50),
    sla_risk_score FLOAT, 
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (internal_ticket_id) REFERENCES tickets(internal_ticket_id)
);

-- 5. Insert a dummy client so we can test our CSV upload
INSERT INTO clients (client_name) VALUES ('Test Corp Initial Setup');