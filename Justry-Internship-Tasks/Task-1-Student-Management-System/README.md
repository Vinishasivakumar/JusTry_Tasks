# Task 1: Student Management System

## Objective
To build a robust, console-based Student Management System using Python and SQLite. This project demonstrates core object-oriented programming configurations, database interactions, error handling, and separation of concerns.

## Features
- **Add Students:** Register new students with their basic details.
- **View Records:** Access and view all the student records in a formatted table.
- **Search System:** Search for a student securely using their unique ID.
- **Grade Management:** Dynamically update and query student grades by subject.
- **Analytics:** Calculate and display statistical data about the student population such as average age and major distributions.
- **Data Export:** Export all records seamlessly into a CSV file format for external analysis.

## Technologies Used
- Python 3.9+
- SQLite3 (Standard Library)
- JSON and CSV handling (Standard Library)
- `dataclasses` and `typing` for robust data models
- `logging` for application trace records

## Setup and Execution

1. **Prerequisites**
   This task uses only the standard library. No additional installations are required but ensure you are running Python 3.9 or higher.

2. **Running the Application**
   Navigate into this folder and execute the main application:
   ```bash
   python main.py
   ```

3. **Logs**
   The application will output logs to the console as well as to an `app.log` file stored in the same repository. Monitor this file for debugging purposes.

## Deliverables
- `main.py`: The CLI interface and main application loop.
- `database.py`: The data layer handling all database queries.
- `requirements.txt`: Empty (or standard linting tools) since no external libraries are needed, keeping the system lightweight.
- `screenshots/`: Reserved for capturing CLI interaction footage.
