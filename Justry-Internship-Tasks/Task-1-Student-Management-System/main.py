"""
Main Application Module for Student Management System
=====================================================

This module serves as the entry point for the Student Management System.
It provides a command-line interface (CLI) for users to interact with
underlying functionalities such as adding students, updating grades,
viewing records, and exporting data.

Author: Justry Intern
Date: 2026-07-05
"""

import sys
import logging
from typing import List, Optional, Dict, Any
from database import StudentDatabase, StudentRecord

# Configure basic logging for the application
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class StudentManagementCLI:
    """
    Command Line Interface class for the Student Management System.
    
    This class handles user interactions, parsing input commands,
    and invoking appropriate methods on the backend database.
    """

    def __init__(self) -> None:
        """
        Initializes the CLI with a connection to the student database.
        """
        logger.info("Initializing Student Management CLI.")
        self.db = StudentDatabase(db_path="students_prod.db")
        self.db.initialize_database()
        self.is_running = True

    def display_menu(self) -> None:
        """
        Displays the main menu options to the user.
        """
        menu = (
            "\n" + "="*50 + "\n"
            "       Student Management System        \n"
            "       Justry Internship Task 1         \n"
            + "="*50 + "\n"
            "1. Add a New Student\n"
            "2. View All Students\n"
            "3. Search for a Student by ID\n"
            "4. Update Student Grades\n"
            "5. Delete a Student Record\n"
            "6. Generate Class Statistics\n"
            "7. Export Data to CSV\n"
            "8. Exit Application\n"
            + "="*50 + "\n"
        )
        print(menu)

    def handle_add_student(self) -> None:
        """
        Prompts user for student details and adds them to the database.
        """
        try:
            print("\n--- Add New Student ---")
            first_name = input("Enter First Name: ").strip()
            last_name = input("Enter Last Name: ").strip()
            age_str = input("Enter Age: ").strip()
            major = input("Enter Major: ").strip()

            # Input validation
            if not first_name or not last_name:
                print("Error: First name and last name are required.")
                return

            age = int(age_str)
            if age <= 0 or age > 120:
                print("Error: Please enter a valid age.")
                return

            student = StudentRecord(
                student_id=0, # Auto-incremented by DB
                first_name=first_name,
                last_name=last_name,
                age=age,
                major=major,
                grades={}
            )

            success = self.db.add_student(student)
            if success:
                print(f"Successfully added student: {first_name} {last_name}")
            else:
                print("Failed to add student. Please check logs.")

        except ValueError:
            logger.error("Invalid age input. Age must be an integer.")
            print("Error: Age must be an integer.")
        except Exception as e:
            logger.exception("An unexpected error occurred while adding student.")
            print(f"Error: {e}")

    def handle_view_all_students(self) -> None:
        """
        Retrieves and displays all students from the database.
        """
        print("\n--- All Student Records ---")
        students = self.db.get_all_students()
        
        if not students:
            print("No student records found in the database.")
            return

        print(f"{'ID':<5} | {'First Name':<15} | {'Last Name':<15} | {'Age':<5} | {'Major':<20}")
        print("-" * 70)
        for s in students:
            print(f"{s.student_id:<5} | {s.first_name:<15} | {s.last_name:<15} | {s.age:<5} | {s.major:<20}")

    def handle_search_student(self) -> None:
        """
        Prompts user for student ID and displays their details.
        """
        print("\n--- Search Student ---")
        student_id_str = input("Enter Student ID to search: ").strip()
        
        try:
            student_id = int(student_id_str)
            student = self.db.get_student_by_id(student_id)
            
            if student:
                print("\nStudent Found:")
                print(f"ID: {student.student_id}")
                print(f"Name: {student.first_name} {student.last_name}")
                print(f"Age: {student.age}")
                print(f"Major: {student.major}")
                print(f"Grades: {student.grades if student.grades else 'No grades recorded.'}")
            else:
                print(f"No student found with ID {student_id}.")

        except ValueError:
            print("Error: Student ID must be a valid integer.")

    def handle_update_grades(self) -> None:
        """
        Updates the grades for a specific student.
        """
        print("\n--- Update Student Grades ---")
        student_id_str = input("Enter Student ID: ").strip()
        
        try:
            student_id = int(student_id_str)
            student = self.db.get_student_by_id(student_id)
            
            if not student:
                print(f"No student found with ID {student_id}.")
                return

            course = input("Enter course name: ").strip()
            grade_str = input(f"Enter grade for {course} (0-100): ").strip()
            
            grade = float(grade_str)
            if grade < 0 or grade > 100:
                print("Error: Grade must be between 0 and 100.")
                return
                
            student.grades[course] = grade
            success = self.db.update_student(student)
            
            if success:
                print(f"Successfully updated grades for {student.first_name} {student.last_name}.")
            else:
                print("Failed to update student grades.")

        except ValueError:
            print("Error: Invalid input for student ID or grade.")

    def handle_delete_student(self) -> None:
        """
        Deletes a student record by ID.
        """
        print("\n--- Delete Student ---")
        student_id_str = input("Enter Student ID to delete: ").strip()
        
        try:
            student_id = int(student_id_str)
            confirm = input(f"Are you sure you want to delete student ID {student_id}? (y/n): ").strip().lower()
            
            if confirm == 'y':
                success = self.db.delete_student(student_id)
                if success:
                    print(f"Student ID {student_id} has been deleted successfully.")
                else:
                    print(f"Failed to delete student. They may not exist.")
            else:
                print("Deletion cancelled.")

        except ValueError:
            print("Error: Student ID must be an integer.")

    def handle_generate_statistics(self) -> None:
        """
        Generates and displays statistics about the student population.
        """
        print("\n--- Student Statistics ---")
        stats = self.db.calculate_statistics()
        
        print(f"Total Students: {stats.get('total_students', 0)}")
        print(f"Average Age: {stats.get('average_age', 0):.2f}")
        
        majors = stats.get('majors_distribution', {})
        print("\nMajor Distribution:")
        for maj, count in majors.items():
            print(f"  - {maj}: {count} student(s)")
            
    def handle_export_csv(self) -> None:
        """
        Exports the current database to a CSV file.
        """
        print("\n--- Export Data ---")
        filename = input("Enter filename for export (default: students_export.csv): ").strip()
        if not filename:
            filename = "students_export.csv"
            
        success = self.db.export_to_csv(filename)
        if success:
            print(f"Successfully exported all records to {filename}")
        else:
            print("An error occurred during export.")

    def run(self) -> None:
        """
        Main application loop.
        """
        logger.info("Starting Student Management System main loop.")
        while self.is_running:
            self.display_menu()
            choice = input("Select an option (1-8): ").strip()

            if choice == '1':
                self.handle_add_student()
            elif choice == '2':
                self.handle_view_all_students()
            elif choice == '3':
                self.handle_search_student()
            elif choice == '4':
                self.handle_update_grades()
            elif choice == '5':
                self.handle_delete_student()
            elif choice == '6':
                self.handle_generate_statistics()
            elif choice == '7':
                self.handle_export_csv()
            elif choice == '8':
                print("Exiting application. Goodbye!")
                logger.info("Application closed by user.")
                self.is_running = False
            else:
                print("Invalid option. Please try again.")

def main():
    """
    Entry point function.
    """
    try:
        app = StudentManagementCLI()
        app.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted. Exiting gracefully.")
        sys.exit(0)
    except Exception as e:
        logger.critical(f"Fatal application error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
