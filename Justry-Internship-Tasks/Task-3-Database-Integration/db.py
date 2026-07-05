"""
Python wrapper for PostgreSQL Database interactions
===================================================

This module connects to a PostgreSQL database utilizing `psycopg2`.
It provides an interface for performing CRUD operations for the Hospital Management API.

Author: Justry Intern
"""

import os
import psycopg2
from psycopg2.extras import RealDictCursor
import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

class DatabaseManager:
    """
    Manages connections and transactions for the hospital PostgreSQL database.
    """
    
    def __init__(self) -> None:
        """
        Initializes the DatabaseManager by reading environment variables for credentials.
        """
        self.host = os.environ.get("DB_HOST", "localhost")
        self.port = os.environ.get("DB_PORT", "5432")
        self.dbname = os.environ.get("DB_NAME", "hospital_db")
        self.user = os.environ.get("DB_USER", "postgres")
        self.password = os.environ.get("DB_PASSWORD", "password")
        
    def get_connection(self):
        """
        Returns a new psycopg2 database connection.
        """
        try:
            conn = psycopg2.connect(
                host=self.host,
                port=self.port,
                dbname=self.dbname,
                user=self.user,
                password=self.password
            )
            return conn
        except psycopg2.Error as e:
            logger.error(f"Failed to connect to PostgreSQL: {e}")
            raise

    def execute_read_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """
        Executes a SELECT query and returns the results as a list of dictionaries.
        """
        output = []
        try:
            with self.get_connection() as conn:
                with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                    cursor.execute(query, params)
                    output = cursor.fetchall()
        except psycopg2.Error as e:
            logger.error(f"Database Read Error: {e}")
        return output
        
    def execute_write_query(self, query: str, params: tuple = None) -> bool:
        """
        Executes an INSERT, UPDATE, or DELETE query.
        Returns True on success, False on failure.
        """
        try:
            with self.get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(query, params)
                conn.commit()
            return True
        except psycopg2.Error as e:
            logger.error(f"Database Write Error: {e}")
            return False

    # --- Specific Hospital Operations ---

    def get_all_patients(self) -> List[Dict[str, Any]]:
        """Retrieve all patients recorded in the hospital system."""
        query = "SELECT * FROM patients ORDER BY last_name, first_name;"
        return self.execute_read_query(query)
        
    def add_patient(self, first_name: str, last_name: str, dob: str, gender: str) -> bool:
        """Register a new patient into the database."""
        query = """
            INSERT INTO patients (first_name, last_name, date_of_birth, gender)
            VALUES (%s, %s, %s, %s);
        """
        return self.execute_write_query(query, (first_name, last_name, dob, gender))

    def get_patient_appointments(self, patient_id: int) -> List[Dict[str, Any]]:
        """Fetch all upcoming and past appointments for a specific patient."""
        query = """
            SELECT a.appointment_id, a.appointment_date, a.status, d.first_name AS doc_first, d.last_name AS doc_last
            FROM appointments a
            JOIN doctors d ON a.doctor_id = d.doctor_id
            WHERE a.patient_id = %s
            ORDER BY a.appointment_date DESC;
        """
        return self.execute_read_query(query, (patient_id,))
        
    def schedule_appointment(self, doc_id: int, pat_id: int, appt_date: str, notes: str = "") -> bool:
        """Schedule a new appointment."""
        query = """
            INSERT INTO appointments (doctor_id, patient_id, appointment_date, status, notes)
            VALUES (%s, %s, %s, 'Scheduled', %s);
        """
        return self.execute_write_query(query, (doc_id, pat_id, appt_date, notes))

    def cancel_appointment(self, appointment_id: int) -> bool:
        """Updates an appointment status to 'Canceled'."""
        query = "UPDATE appointments SET status = 'Canceled' WHERE appointment_id = %s;"
        return self.execute_write_query(query, (appointment_id,))

# Basic script test runner
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    logger.info("Initializing DB Manager...")
    db = DatabaseManager()
    
    # Example usage (Ensure PostgreSQL is running locally with defined creds before testing)
    # print(db.get_all_patients())
