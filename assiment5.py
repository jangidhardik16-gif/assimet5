# ---------------------------------
# 1) Create CSV Address Book
# ---------------------------------

import csv

with open("address_book.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Address", "Mobile", "Email"])

    n = int(input("Enter number of records (2-3): "))

    for i in range(n):
        name = input("Enter Name: ")
        address = input("Enter Address: ")
        mobile = input("Enter Mobile: ")
        email = input("Enter Email: ")

        writer.writerow([name, address, mobile, email])

print("CSV File Created Successfully")


# ---------------------------------
# 2) DATABASE Practice (SQLite)
# ---------------------------------

import sqlite3

conn = sqlite3.connect("college.db")
cur = conn.cursor()


# Create Tables
cur.execute("""
CREATE TABLE IF NOT EXISTS Students(
id INTEGER PRIMARY KEY,
name TEXT,
age INTEGER
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Courses(
course_id INTEGER PRIMARY KEY,
course_name TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Marks(
student_id INTEGER,
marks INTEGER
)
""")


# Insert Records
cur.execute("INSERT INTO Students VALUES (1,'Ram',20)")
cur.execute("INSERT INTO Students VALUES (2,'Shyam',21)")

cur.execute("INSERT INTO Courses VALUES (101,'Python')")
cur.execute("INSERT INTO Courses VALUES (102,'Database')")

cur.execute("INSERT INTO Marks VALUES (1,90)")
cur.execute("INSERT INTO Marks VALUES (2,85)")


# Select Operations
print("\nAll Students")
for row in cur.execute("SELECT * FROM Students"):
    print(row)

print("\nStudents Age > 20")
for row in cur.execute(
        "SELECT * FROM Students WHERE age>20"):
    print(row)


# Update Data
cur.execute("""
UPDATE Students
SET age=22
WHERE id=2
""")


# Delete Data
cur.execute("""
DELETE FROM Marks
WHERE student_id=2
""")


print("\nAfter Update")
for row in cur.execute("SELECT * FROM Students"):
    print(row)

print("\nMarks Table")
for row in cur.execute("SELECT * FROM Marks"):
    print(row)


conn.commit()
conn.close()

print("\nDatabase Operations Completed")