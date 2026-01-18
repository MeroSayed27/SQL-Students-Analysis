import pandas as pd
import sqlite3

print("=" * 60)
print("LEFT JOIN BETWEEN TWO TABLES")
print("=" * 60)

# ============================================
# STEP 1: CONNECT TO DATABASE
# ============================================
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
print("✅ Connected to Database\n")

# ============================================
# STEP 2: CREATE/LOAD STUDENTS TABLE
# ============================================
print("STEP 1: LOAD STUDENTS TABLE")
print("-" * 60)

# Load students from CSV
df_students = pd.read_csv('maven-student-grades-db/students.csv')
print(f"Students loaded: {len(df_students)} records\n")
print(df_students.head(3))
print()

# ============================================
# STEP 3: CREATE STUDENT GRADES TABLE
# ============================================
print("STEP 2: CREATE STUDENT GRADES TABLE")
print("-" * 60)

# Create sample grades datas
grades_data = {
    'id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16],  # Note: 15 and 16 won't have matches
    'subject': ['Math', 'English', 'Science', 'Math', 'English', 'Science', 'Math', 'English', 'Science', 'Math', 'Math', 'English'],
    'grade': ['A', 'B', 'A', 'B+', 'A', 'B', 'A', 'C', 'B+', 'A', 'A', 'B'],
    'marks': [95, 85, 92, 88, 90, 87, 93, 75, 84, 91, 96, 82]
}

df_grades = pd.DataFrame(grades_data)
print(f"Grades created: {len(df_grades)} records\n")
print(df_grades.head(3))
print()

# ============================================
# STEP 4: INSERT DATA INTO TABLES
# ============================================
print("STEP 3: INSERT DATA INTO TABLES")
print("-" * 60)

# Insert students table
df_students.to_sql('students', conn, if_exists='replace', index=False)
print("✅ Students table created")

# Insert grades table
df_grades.to_sql('student_grades', conn, if_exists='replace', index=False)
print("✅ Student_grades table created\n")

# ============================================
# STEP 5: LEFT JOIN QUERY
# ============================================
print("STEP 4: PERFORM LEFT JOIN")
print("-" * 60)

left_join_query = """
SELECT 
    s.id,
    s.student_name,
    s.gpa,
    sg.subject,
    sg.grade,
    sg.marks
FROM students s
LEFT JOIN student_grades sg ON s.id = sg.id
ORDER BY s.id, sg.subject
"""

df_result = pd.read_sql_query(left_join_query, conn)

print("LEFT JOIN Result: (Students LEFT JOIN Grades)")
print("- Shows ALL students")
print("- Includes their grades (if any)")
print("- NULLs where student has no grades\n")
print(df_result)
print()

# ============================================
# STEP 6: ALTERNATIVE JOINS
# ============================================
print("STEP 5: OTHER JOIN TYPES")
print("-" * 60)

# INNER JOIN - Only students with grades
inner_join = """
SELECT s.id, s.student_name, sg.subject, sg.grade
FROM students s
INNER JOIN student_grades sg ON s.id = sg.id
LIMIT 5
"""
print("\nINNER JOIN (Only students WITH grades):")
print(pd.read_sql_query(inner_join, conn))

# RIGHT JOIN (simulated in SQLite)
right_join = """
SELECT student_grades.id, students.student_name,
        student_grades.subject, student_grades.grade, student_grades.marks
FROM students LEFT JOIN student_grades
    ON students.id = student_grades.id
"""

print("\nRIGHT JOIN (All grades + matching students):")
print(pd.read_sql_query(right_join, conn))


# ============================================
# STEP 7: CLOSE CONNECTION
# ============================================
cursor.close()
conn.close()
