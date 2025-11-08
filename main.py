import psycopg2
import datetime
# Codfe which will connect to the postgre database, Code modelled from https://www.geeksforgeeks.org/python/postgresql-python-querying-data/
def server_connect():
    try:
        return psycopg2.connect(
            database = "A3Lib",
            user = "postgres",
            password = "112263",
            host = "127.0.0.1",
            port = 5432,
        )
    except:
        return False


conn = server_connect()
if conn:
    print("Successfully connected")
else:
    print("Connection failed")

# cursor for executing SQL commands
cursor = conn.cursor()

# Selects all students from database using SELECT
def getAllStudents():
    cursor.execute("SELECT * FROM students")
    stulist = cursor.fetchall()
    for row in stulist:
        print(row)

#  Adds a students with the specified values to the database using INSERT
def addStudent(first_name, last_name, email, enrollment_date):
    try:
        cursor.execute(f"INSERT INTO students (first_name, last_name, email, enrollment_date) VALUES ('{first_name}', '{last_name}', '{email}', '{enrollment_date}')")
    except psycopg2.Error as error:
        print(f"Error Occurred inserting new student: {error}")

# updates the email of the student of the specified ID using UPDATE
def updateStudentEmail(student_id, new_email):
    try:
        cursor.execute(f"UPDATE students SET email = '{new_email}' WHERE student_id = {student_id}")
    except psycopg2.Error as error:
        print(f"Error occurred updating email: {error}")

# Deletes a student with the specified ID from the database using DELETE
def deleteStudent(student_id):
    try:
        cursor.execute(f"DELETE FROM students WHERE student_id = {student_id}")
    except psycopg2.Error as error:
        print(f"Error occurred deleting student: {error}")


# The main control flow for the application, uses a simple while loop menuing system to accept user input
def main():
    running = True
    while running:
        menuChoice = input(f"Make your selection:\n1. Display all students\n2. Add a new student\n3. Update a student's email\n4. Delete a studeent\n5. Commit Changes to the database\n6. Exit \n>")
        match menuChoice:
            case "1":
                getAllStudents()
                input('Press Enter to return to the main menu')
            case "2":
                first_name = input("Enter new student's first name: ")
                last_name = input("Enter new student's last name: ")
                email = input("Enter new student's email (must be unique): ")
                year = int(input('Enter year of enrollment: '))
                month = int(input("Enter Month of Enrollment (Number please): "))
                day = int(input("Enter day of Enrollment (Just the number): "))
                addStudent(first_name, last_name, email, datetime.date(year, month, day))
            case "3":
                id = input("Enter the student ID of the student whose email you want to change: ")
                new_email = input("Enter the new Email: ")
                updateStudentEmail(id, new_email)
            case "4":
                id = input("Enter the id of the student you want to delete: ")
                deleteStudent(id)
            case "5":
                conn.commit()
                print("Database Changes committed")
            case "6":
                cursor.close()
                running = False








main()