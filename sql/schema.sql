-- Salary sheet: one row per employee compensation record
CREATE TABLE IF NOT EXISTS salary_sheet (
    id INTEGER NOT NULL,
    designation TEXT NOT NULL,
    salary REAL NOT NULL,
    effective_year INTEGER DEFAULT 2025
);

-- Directory: person identity (separate from payroll — mirrors HR master vs payroll in RPA)
CREATE TABLE IF NOT EXISTS employee_directory (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
