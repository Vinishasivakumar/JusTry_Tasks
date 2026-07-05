# Task 3: Database Integration

## Objective
To design a relational database schema for a complex system (Hospital Management) and write a Python database layer utilizing best practices for safe database queries.

## Design
This task simulates an enterprise backend environment using PostgreSQL.

1. **`database.sql`**: Contains the complete schema creation script. Including:
   - DDL (Data Definition Language) for creating tables (`departments`, `doctors`, `patients`, `appointments`).
   - Foreign Key relationships adhering to Referential Integrity.
   - Indexing on frequently searched columns to optimize query lookups.
   - Realistic seed data to test queries.

2. **`db.py`**: A Python module using `psycopg2`.
   - Protects against SQL injections by strictly using parameterized queries.
   - Contains a robust wrapper (`DatabaseManager`) managing context-controlled `psycopg2` connections and cursors.
   - Returns responses as lists of dictionaries via `RealDictCursor` for seamless API integration.

## Setup Requirements

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Database Settings**
   Set your local PostgreSQL details as environment variables. Default fallback:
   - `DB_HOST=localhost`
   - `DB_PORT=5432`
   - `DB_USER=postgres`
   - `DB_PASSWORD=password`
   - `DB_NAME=hospital_db`

3. **Deploy Schema**
   Initialize the schema by loading `database.sql` into your Postgres client (e.g., pgAdmin, psql):
   ```bash
   psql -U postgres -d hospital_db -f database.sql
   ```
