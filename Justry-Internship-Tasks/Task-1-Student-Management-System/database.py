import sqlite3
import json
import csv
import logging
from typing import List, Optional, Dict, Any, Tuple
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

@dataclass
class StudentRecord:
    """
    Data class representing a single student record.
    """
    student_id: int
    first_name: str
    last_name: str
    age: int
    major: str
    grades: Dict[str, float] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert the record to a dictionary."""
        return {
            "student_id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "age": self.age,
            "major": self.major,
            "grades": self.grades
        }

class StudentDatabase:
    """
    Handles all database operations for the student management system.
    Uses SQLite as the underlying database engine.
    """
    
    def __init__(self, db_path: str = "students.db") -> None:
        """
        Initialize the database connection wrapper.
        
        :param db_path: Path to the SQLite database file.
        """
        self.db_path = db_path
        
    def _get_connection(self) -> sqlite3.Connection:
        """
        Create and return a new SQLite database connection.
        
        :return: A sqlite3 Connection object.
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def initialize_database(self) -> None:
        """
        Create necessary tables if they do not exist.
        """
        logger.info("Initializing database schema if not exists.")
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            age INTEGER NOT NULL,
            major TEXT NOT NULL,
            grades TEXT
        );
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(create_table_sql)
                conn.commit()
                logger.info("Database schema initialized successfully.")
        except sqlite3.Error as e:
            logger.error(f"Database initialization error: {e}")
            raise

    def add_student(self, student: StudentRecord) -> bool:
        """
        Insert a new student document into the database.
        
        :param student: StudentRecord object containing the data.
        :return: True if successful, False otherwise.
        """
        insert_sql = """
        INSERT INTO students (first_name, last_name, age, major, grades)
        VALUES (?, ?, ?, ?, ?)
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                grades_json = json.dumps(student.grades)
                cursor.execute(insert_sql, (
                    student.first_name, 
                    student.last_name, 
                    student.age, 
                    student.major, 
                    grades_json
                ))
                conn.commit()
                logger.info(f"Inserted student: {student.first_name} {student.last_name}")
                return True
        except sqlite3.Error as e:
            logger.error(f"Error adding student: {e}")
            return False

    def get_all_students(self) -> List[StudentRecord]:
        """
        Retrieve all student records from the database.
        
        :return: A list of StudentRecord objects.
        """
        select_sql = "SELECT * FROM students ORDER BY last_name, first_name"
        students = []
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(select_sql)
                rows = cursor.fetchall()
                
                for row in rows:
                    grades = json.loads(row['grades']) if row['grades'] else {}
                    student = StudentRecord(
                        student_id=row['id'],
                        first_name=row['first_name'],
                        last_name=row['last_name'],
                        age=row['age'],
                        major=row['major'],
                        grades=grades
                    )
                    students.append(student)
        except sqlite3.Error as e:
            logger.error(f"Error retrieving all students: {e}")
            
        return students

    def get_student_by_id(self, student_id: int) -> Optional[StudentRecord]:
        """
        Retrieve a specific student by ID.
        
        :param student_id: The integer ID of the student.
        :return: StudentRecord if found, else None.
        """
        select_sql = "SELECT * FROM students WHERE id = ?"
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(select_sql, (student_id,))
                row = cursor.fetchone()
                
                if row:
                    grades = json.loads(row['grades']) if row['grades'] else {}
                    return StudentRecord(
                        student_id=row['id'],
                        first_name=row['first_name'],
                        last_name=row['last_name'],
                        age=row['age'],
                        major=row['major'],
                        grades=grades
                    )
        except sqlite3.Error as e:
            logger.error(f"Error retrieving student {student_id}: {e}")
            
        return None

    def update_student(self, student: StudentRecord) -> bool:
        """
        Update an existing student's data.
        
        :param student: The updated StudentRecord object.
        :return: True if successful, False otherwise.
        """
        update_sql = """
        UPDATE students
        SET first_name = ?, last_name = ?, age = ?, major = ?, grades = ?
        WHERE id = ?
        """
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                grades_json = json.dumps(student.grades)
                cursor.execute(update_sql, (
                    student.first_name,
                    student.last_name,
                    student.age,
                    student.major,
                    grades_json,
                    student.student_id
                ))
                if cursor.rowcount > 0:
                    conn.commit()
                    return True
                return False
        except sqlite3.Error as e:
            logger.error(f"Error updating student {student.student_id}: {e}")
            return False

    def delete_student(self, student_id: int) -> bool:
        """
        Delete a student from the database.
        
        :param student_id: ID of the student to delete.
        :return: True if successful, False otherwise.
        """
        delete_sql = "DELETE FROM students WHERE id = ?"
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(delete_sql, (student_id,))
                if cursor.rowcount > 0:
                    conn.commit()
                    logger.info(f"Deleted student ID: {student_id}")
                    return True
                return False
        except sqlite3.Error as e:
            logger.error(f"Error deleting student {student_id}: {e}")
            return False

    def calculate_statistics(self) -> Dict[str, Any]:
        """
        Calculate various statistics across all students.
        
        :return: Dictionary containing statistical data.
        """
        students = self.get_all_students()
        if not students:
            return {"total_students": 0, "average_age": 0.0, "majors_distribution": {}}
            
        total_students = len(students)
        total_age = sum(s.age for s in students)
        
        majors_dist = {}
        for s in students:
            majors_dist[s.major] = majors_dist.get(s.major, 0) + 1
            
        return {
            "total_students": total_students,
            "average_age": total_age / total_students,
            "majors_distribution": majors_dist,
        }

    def export_to_csv(self, filename: str) -> bool:
        """
        Export all student records to a CSV file.
        
        :param filename: The output CSV file path.
        :return: True if export was successful.
        """
        students = self.get_all_students()
        try:
            with open(filename, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['ID', 'First Name', 'Last Name', 'Age', 'Major', 'Grades'])
                
                for s in students:
                    grades_str = ", ".join([f"{k}:{v}" for k, v in s.grades.items()])
                    writer.writerow([
                        s.student_id, 
                        s.first_name, 
                        s.last_name, 
                        s.age, 
                        s.major, 
                        grades_str
                    ])
            return True
        except IOError as e:
            logger.error(f"Error exporting to CSV: {e}")
            return False
