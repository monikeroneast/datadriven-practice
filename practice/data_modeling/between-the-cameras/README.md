# Between the Cameras

*Nobody saw that car leave*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/between_the_cameras)

## How it went

| | |
|---|---|
| Solved | 2026-12-31 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Constraints, Data Types, Entities, Foreign Keys, Grain Definition, One-to-Many, Pre-Aggregation, Primary Keys |

## The design

```mermaid
erDiagram
    dim_sections {
        INT section_id PK
        VARCHAR section_name
        DECIMAL section_distance
    }
    dim_vehicles {
        INT vehicle_id PK
        VARCHAR vehicle_number
    }
    fact_crossings {
        BIGINT crossing_id PK
        INT section_id FK
        INT vehicle_id FK
        TIMESTAMP entry_time
        TIMESTAMP exit_time
    }
    dim_vehicles only one optionally to one or more fact_crossings : "vehicle_id"
    dim_sections only one optionally to one or more fact_crossings : "section_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
