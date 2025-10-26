import mysql.connector as ms

mydb = ms.connect(
    host='localhost',
    user='root',
    password='VIruS@123')

cursor = mydb.cursor()

# Create the database
cursor.execute("CREATE DATABASE IF NOT EXISTS course_planner")
cursor.execute("USE course_planner")

# Create the tables (taken from the relational schema)
# 1. SYSTEM_ADMIN (admin_id, role, admin_name, email)
cursor.execute()

# 2. ACCOUNT (admin_id, username, email, password, MFA)
cursor.execute()

# 3. STUDENT (weak entity) (ucid, username, name, email, degree, year_of_study, status)
cursor.execute()

# 4. INSTRUCTOR (weak entity) (name, email, username, officeHours, officeRoom)
cursor.execute()

# 5. SECTION (weak entity) (section_id, course_code, time, capacity, email, instructor_name)
cursor.execute()

# 6. TIME_SLOT (slot_id, day, time)
cursor.execute()

# 7. COURSE (course_code, course_name, course_description, prerequisite, antirequisite)
cursor.execute()

# 8. ROOM (room_number, building, capacity)
cursor.execute()

# 9. REGISTERED_IN (ucid, section_id, status)
cursor.execute()

# 10. SCHEDULED_IN (section_id, slot_id)
cursor.execute()

# 11. HELD_IN (section_id, room_number)
cursor.execute()
