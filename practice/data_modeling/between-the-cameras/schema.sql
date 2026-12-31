CREATE TABLE dim_sections (
    section_id INT,
    section_name VARCHAR,
    section_distance DECIMAL,
    PRIMARY KEY (section_id)
);

CREATE TABLE dim_vehicles (
    vehicle_id INT,
    vehicle_number VARCHAR,
    PRIMARY KEY (vehicle_id)
);

CREATE TABLE fact_crossings (
    crossing_id BIGINT,
    section_id INT,
    vehicle_id INT,
    entry_time TIMESTAMP,
    exit_time TIMESTAMP,
    PRIMARY KEY (crossing_id)
);

ALTER TABLE fact_crossings
    ADD FOREIGN KEY (vehicle_id) REFERENCES dim_vehicles (vehicle_id);

ALTER TABLE fact_crossings
    ADD FOREIGN KEY (section_id) REFERENCES dim_sections (section_id);
