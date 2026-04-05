DELETE FROM salary_sheet;
DELETE FROM employee_directory;

INSERT INTO employee_directory (id, name) VALUES
(1, 'Asha Kumar'),
(2, 'Ben Ortiz'),
(3, 'Chen Wei'),
(4, 'Dina Patel'),
(5, 'Elena Rossi'),
(6, 'Frank Dubois'),
(7, 'Gia Novak');
-- Gia has no salary_sheet rows — use for LEFT JOIN / NOT EXISTS drills.

-- Multiple rows per person possible (promotions, corrections — like RPA ingesting monthly files)
INSERT INTO salary_sheet (id, designation, salary, effective_year) VALUES
(1, 'Developer', 72000, 2025),
(1, 'Developer', 74000, 2026),
(2, 'Developer', 68000, 2025),
(3, 'QA', 62000, 2025),
(3, 'QA', 64000, 2026),
(4, 'Developer', 95000, 2025),
(5, 'Manager', 110000, 2025),
(6, 'QA', 58000, 2025);
