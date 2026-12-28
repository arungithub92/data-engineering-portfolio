CREATE TABLE IF NOT EXISTS system_metrics(
 id BIGINT AUTO_INCREMENT PRIMARY KEY,event_id VARCHAR(64) NOT NULL UNIQUE,
 event_time DATETIME(3) NOT NULL,host_name VARCHAR(100) NOT NULL,
 cpu_percent DECIMAL(5,2) NOT NULL,memory_percent DECIMAL(5,2) NOT NULL,
 disk_percent DECIMAL(5,2) NOT NULL,ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
 INDEX idx_metrics_event_time(event_time)
);
