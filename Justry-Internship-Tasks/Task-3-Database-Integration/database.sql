-- Task 3: Database Integration PostgreSQL Schema Setup
-- Author: Justry Intern
-- Description: Creates the baseline tables, relationships, and indices for a mock Hospital Data System.

-- Prevent notices about table creation if they already exist
DROP TABLE IF EXISTS appointments CASCADE;
DROP TABLE IF EXISTS patients CASCADE;
DROP TABLE IF EXISTS doctors CASCADE;
DROP TABLE IF EXISTS departments CASCADE;

-- 1. Departments Table
CREATE TABLE departments (
    department_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    head_doctor_name VARCHAR(100),
    contact_number VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Doctors Table
CREATE TABLE doctors (
    doctor_id SERIAL PRIMARY KEY,
    department_id INTEGER NOT NULL,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    specialization VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    hire_date DATE NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments (department_id) ON DELETE SET NULL
);

-- 3. Patients Table
CREATE TABLE patients (
    patient_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(10),
    blood_group VARCHAR(5),
    contact_phone VARCHAR(20),
    emergency_contact VARCHAR(20),
    medical_history TEXT,
    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 4. Appointments Table (Join Table linking Doctors and Patients)
CREATE TABLE appointments (
    appointment_id SERIAL PRIMARY KEY,
    doctor_id INTEGER NOT NULL,
    patient_id INTEGER NOT NULL,
    appointment_date TIMESTAMP NOT NULL,
    status VARCHAR(20) DEFAULT 'Scheduled', -- Scheduled, Completed, Canceled
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id) ON DELETE CASCADE,
    FOREIGN KEY (patient_id) REFERENCES patients (patient_id) ON DELETE CASCADE
);

-- --- INDEXES FOR PERFORMANCE ---
CREATE INDEX idx_patients_name ON patients(last_name, first_name);
CREATE INDEX idx_appointments_date ON appointments(appointment_date);
CREATE INDEX idx_doctors_specialization ON doctors(specialization);

-- --- SEED DATA ---
INSERT INTO departments (name, head_doctor_name, contact_number) VALUES
('Cardiology', 'Dr. Smith', '555-0101'),
('Neurology', 'Dr. Adams', '555-0102'),
('Pediatrics', 'Dr. Johnson', '555-0103');

INSERT INTO doctors (department_id, first_name, last_name, specialization, email, hire_date) VALUES
(1, 'John', 'Smith', 'Interventional Cardiology', 'jsmith@hospital.com', '2015-06-01'),
(2, 'Sarah', 'Adams', 'Neurosurgeon', 'sadams@hospital.com', '2018-09-15'),
(3, 'Emily', 'Johnson', 'General Pediatrics', 'ejohnson@hospital.com', '2020-01-10');

INSERT INTO patients (first_name, last_name, date_of_birth, gender, blood_group, contact_phone, medical_history) VALUES
('Michael', 'Scott', '1965-03-15', 'Male', 'O+', '555-0200', 'No prior severe illnesses.'),
('Pam', 'Beesly', '1979-10-01', 'Female', 'A-', '555-0201', 'Allergic to penicillin.');

INSERT INTO appointments (doctor_id, patient_id, appointment_date, status, notes) VALUES
(1, 1, '2026-08-15 09:30:00', 'Scheduled', 'Routine heart checkup.'),
(3, 2, '2026-08-16 11:00:00', 'Scheduled', 'General consultation.');
