# Activity 11 (Lab 11) - Databases & SQL with Python
# Each "# %%" marks a notebook-style cell (works in VS Code or as a plain script).

# %% ---------------------------------------------------------------
# 2. Create and connect to a SQLite Database
# ------------------------------------------------------------------
print("=== 2. Create and connect to a SQLite Database ===")

# Step 1: Import the sqlite3 module
import sqlite3

# Step 2: Connect to (or create) a local database file named 'students.db'
conn = sqlite3.connect("students.db")

# Step 3: Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Step 4: Display confirmation message
print("Connected to students.db")

# Try It: check the type of connection and cursor objects
print(type(conn), type(cursor))

# %% ---------------------------------------------------------------
# 3. Create a Table
# ------------------------------------------------------------------
print("\n=== 3. Create a Table ===")

# Step 1: Write the SQL command to create a table
create_table_query = """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    course TEXT NOT NULL,
    year_level INTEGER NOT NULL
)
"""

# Step 2: Execute the SQL command using the cursor
cursor.execute(create_table_query)

# Step 3: Commit the transaction to save changes
conn.commit()

# Step 4: Display success message
print("Table 'students' created successfully.")

# Try It: list all tables to verify that the students table exists
# Step 1: Query the database for existing tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")

# Step 2: Fetch and display results
print("Tables in database:", cursor.fetchall())

# %% ---------------------------------------------------------------
# 4. Insert Sample Data into the Table
# ------------------------------------------------------------------
print("\n=== 4. Insert Sample Data ===")

# Step 1: Define a list of sample student records (tuples)
students = [
    ("Anna Reyes", "BS ECE", 3),
    ("Carlos Dela Cruz", "BS EE", 2),
    ("Mika Santos", "BS CE", 1)
]

# Step 2: Write a parameterized SQL INSERT query
insert_query = """
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
"""

# Step 3: Use executemany() to insert all records at once
cursor.executemany(insert_query, students)

# Step 4: Commit the transaction
conn.commit()

# Step 5: Display confirmation message
print("Sample data inserted into 'students' table.")

# Try It: display all inserted records
# Step 1: Query all records from the students table
cursor.execute("SELECT * FROM students")

# Step 2: Fetch and display the results
rows = cursor.fetchall()
for row in rows:
    print(row)

# %% ---------------------------------------------------------------
# 5. Query the Data
# ------------------------------------------------------------------
print("\n=== 5. Query the Data ===")

# Step 1: Retrieve all records from the students table
cursor.execute("SELECT * FROM students")
print("All Students:")
for row in cursor.fetchall():
    print(row)

# Step 2: Filter results - show only BS ECE students
cursor.execute("SELECT * FROM students WHERE course = 'BS ECE'")
print("\nBS ECE Students:")
print(cursor.fetchall())

# Step 3: Sort records by year_level in descending order
cursor.execute("SELECT * FROM students ORDER BY year_level DESC")
print("\nSorted by Year Level:")
print(cursor.fetchall())

# Step 4: Limit the results to the top 2 records
cursor.execute("SELECT * FROM students LIMIT 2")
print("\nTop 2 Students:")
print(cursor.fetchall())

# Try It: retrieve all BS CE students who are in the year level 1 or above
cursor.execute("SELECT * FROM students WHERE course = 'BS CE' AND year_level >= 1")

print("Filtered list of BS COE students:")
print(cursor.fetchall())

# %% ---------------------------------------------------------------
# 6. Update and Delete Records
# ------------------------------------------------------------------
print("\n=== 6. Update and Delete Records ===")

# Step 1: Update year level of a student
cursor.execute("""
UPDATE students
SET year_level = 4
WHERE full_name = 'Anna Reyes'
""")
conn.commit()
print("Updated Anna Reyes to 4th year.")

# Step 2: Delete a student record
cursor.execute("""
DELETE FROM students
WHERE full_name = 'Carlos Dela Cruz'
""")
conn.commit()
print("Deleted Carlos Dela Cruz from the database.")

# Try It: update the record of Mika Santos to the 2nd year
cursor.execute("""
UPDATE students
SET year_level = 2
WHERE full_name = 'Mika Santos'
""")
conn.commit()

print("Mika Santos has been updated to 2nd year.")

# %% ---------------------------------------------------------------
# 7. Use Aggregate Functions
# ------------------------------------------------------------------
print("\n=== 7. Use Aggregate Functions ===")

# Step 1: Count total number of students
cursor.execute("SELECT COUNT(*) FROM students")
print("Total Students:", cursor.fetchone()[0])

# Step 2: Calculate the average year level
cursor.execute("SELECT AVG(year_level) FROM students")
print("Average Year Level:", cursor.fetchone()[0])

# Step 3: Group records by course
cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course")
print("Students per Course:", cursor.fetchall())

# Try It: count how many students are enrolled in each course
cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course")

print("Total number of students per course:")
print(cursor.fetchall())

# %% ---------------------------------------------------------------
# 8. Close the Database Connection
# ------------------------------------------------------------------
print("\n=== 8. Close the Database Connection ===")

# Step 1: Close the cursor
cursor.close()

# Step 2: Close the connection
conn.close()

# Step 3: Display closing message
print("Database connection closed.")

# %% ---------------------------------------------------------------
# 9. Insert Data via User Input
# (the connection was closed in Procedure 8, so it is reopened here)
# ------------------------------------------------------------------
print("\n=== 9. Insert Data via User Input ===")
conn = sqlite3.connect("students.db")

# Step 1: Prompt the user for student details
full_name = input("Enter full name: ")
course = input("Enter course (e.g., BS ECE): ")
year_level = int(input("Enter year level (e.g., 1, 2, 3): "))

# Step 2: Insert the new student record into the database
cursor = conn.cursor()
cursor.execute("""
INSERT INTO students (full_name, course, year_level)
VALUES (?, ?, ?)
""", (full_name, course, year_level))
conn.commit()

# Step 3: Confirm success
print("Student record successfully added.")

# Try It: check that the record was added using SELECT *
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

# %% ---------------------------------------------------------------
# 10. Reset Table Records for Testing
# ------------------------------------------------------------------
print("\n=== 10. Reset Table Records for Testing ===")

# Step 1: Clear the table and reset the auto-increment value
cursor.execute("DELETE FROM students")
conn.commit()

cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")
conn.commit()

print("All records deleted. ID counter reset.")

# The table is now empty, so the Procedure 4 sample data is inserted again
# so that Procedures 11-14 have records to work with.
cursor.executemany(insert_query, students)
conn.commit()

# %% ---------------------------------------------------------------
# 11. Export Query Results to CSV File
# ------------------------------------------------------------------
print("\n=== 11. Export Query Results to CSV File ===")
import csv

# Step 1: Retrieve all records
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

# Step 2: Write to CSV
with open("students_export.csv", "w", newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Full Name", "Course", "Year Level"])
    writer.writerows(rows)

print("Data exported to 'students_export.csv'.")

# %% ---------------------------------------------------------------
# 12. Create and Join Tables
# ------------------------------------------------------------------
print("\n=== 12. Create and Join Tables ===")

# Step 1: Create the courses table
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_code TEXT PRIMARY KEY,
    description TEXT NOT NULL
)
""")
conn.commit()

# Step 2: Insert data into the courses table
course_data = [
    ("BS ECE", "Electronics and Communications Engineering"),
    ("BS EE", "Electrical Engineering"),
    ("BS COE", "Computer Engineering"),
    ("BS CE", "Civil Engineering")
]

cursor.executemany("""
INSERT OR IGNORE INTO courses (course_code, description)
VALUES (?, ?)
""", course_data)
conn.commit()

# Step 3: Write a JOIN query to combine student names with their course descriptions
cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
""")

# Step 4: Display results
for row in cursor.fetchall():
    print(row)

# %% ---------------------------------------------------------------
# 13. Create and Join Tables (filter and sort)
# ------------------------------------------------------------------
print("\n=== 13. Join with Filtering and Sorting ===")

# Step 1: Write a JOIN query with filtering and sorting
cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
WHERE s.course = 'BS CE'
ORDER BY s.full_name ASC
""")

# Step 2: Display the filtered and sorted results
for row in cursor.fetchall():
    print(row)

# Try It: modify the filter to display only students from "BS ECE", sorted by full_name
cursor.execute("""
SELECT s.full_name, s.course, c.description
FROM students s
JOIN courses c ON s.course = c.course_code
WHERE s.course = 'BS ECE'
ORDER BY s.full_name ASC
""")
print("BS ECE students:")
for row in cursor.fetchall():
    print(row)

# %% ---------------------------------------------------------------
# 14. Search for Records Using Pattern Matching
# ------------------------------------------------------------------
print("\n=== 14. Search Using Pattern Matching ===")

# Part A - Static query (for demonstration only)
cursor.execute("""
SELECT * FROM students
WHERE full_name LIKE '%Reyes%'
""")
print("Static search result:")
for row in cursor.fetchall():
    print(row)

# Part B - Parameterized query with user input
keyword = input("Enter a name keyword to search: ")
cursor.execute("""
SELECT * FROM students
WHERE full_name LIKE ?
""", ('%' + keyword + '%',))

print("Search results:")
for row in cursor.fetchall():
    print(row)

# %% Close the connection when done
cursor.close()
conn.close()
