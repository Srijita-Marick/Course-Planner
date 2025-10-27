import mysql.connector as ms

mydb = ms.connect(
    host="localhost",
    user="root",
    password="password1234")

cursor = mydb.cursor()

# Create the database
cursor.execute("CREATE DATABASE IF NOT EXISTS coursePlannerDatabase")
cursor.execute("USE coursePlannerDatabase")

# Create the tables (taken from the relational schema)
# 1. SYSTEM_ADMIN (admin_id, role, admin_name, email)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS SYSTEM_ADMIN (
        admin_id INT AUTO_INCREMENT PRIMARY KEY,
        role VARCHAR(50) NOT NULL,
        admin_name VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE )""")           # What are the roles we want to encode?

# 2. ACCOUNT (admin_id, username, email, password, MFA)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS ACCOUNT (
        admin_id INT, 
        username VARCHAR(50) PRIMARY KEY, 
        email VARCHAR(100) NOT NULL UNIQUE, 
        password VARCHAR(255) NOT NULL, 
        MFA VARCHAR(100),
        FOREIGN KEY (admin_id) REFERENCES SYSTEM_ADMIN(admin_id)) )""")      # Check if this can be null

# 3. STUDENT (weak entity) (ucid, username, name, email, degree, year_of_study, status)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS STUDENT (
        ucid VARCHAR(10),               
        username VARCHAR(50), 
        name VARCHAR(100) NOT NULL, 
        email VARCHAR(100) NOT NULL UNIQUE, 
        degree VARCHAR(100), 
        year_of_study INT, 
        status VARCHAR(20),
        PRIMARY KEY (ucid, username),
        FOREIGN KEY (username) REFERENCES ACCOUNT(username) ON DELETE CASCADE )""")  # Should this still be here?, Should we change ucid since its Ucalgary specific?

# 4. INSTRUCTOR (weak entity) (name, email, username, office_hours, office_room)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS INSTRUCTOR (
        name VARCHAR(100), 
        email VARCHAR(100), 
        username VARCHAR(50), 
        office_hours VARCHAR(100), 
        office_room VARCHAR(50),
        PRIMARY KEY (email, username),
        FOREIGN KEY (username) REFERENCES ACCOUNT(username) ON DELETE CASCADE )""")

# 5. SECTION (weak entity) (section_id, course_code, time, capacity, instructor_name, email)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS SECTION (
        section_id INT, 
        course_code VARCHAR(20), 
        time VARCHAR(100), 
        capacity INT NOT NULL, 
        instructor_name VARCHAR(100),
        email VARCHAR(100),
        PRIMARY KEY (section_id, course_code),
        FOREIGN KEY (course_code) REFERENCES COURSE(course_code) ON DELETE CASCADE,
        FOREIGN KEY (email) REFERENCES INSTRUCTOR(email) )""")

# 6. TIME_SLOT (slot_id, day, time)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS TIME_SLOT (
        slot_id INT AUTO_INCREMENT PRIMARY KEY, 
        day VARCHAR(20) NOT NULL, 
        time VARCHAR(50) NOT NULL )""")

# 7. COURSE (course_code, course_name, course_description, prerequisite, antirequisite)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS COURSE (
        course_code VARCHAR(20) PRIMARY KEY, 
        course_name VARCHAR(200) NOT NULL, 
        course_description TEXT, 
        prerequisite VARCHAR(500), 
        antirequisite VARCHAR(500) )""")

# 8. ROOM (room_number, building, capacity)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS ROOM (
        room_number VARCHAR(20) PRIMARY KEY, 
        building VARCHAR(100) NOT NULL, 
        capacity INT NOT NULL)""")

# 9. REGISTERED_IN (ucid, section_id, status)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS REGISTERED_IN (
        ucid VARCHAR(20), 
        section_id INT, 
        status VARCHAR(20) DEFAULT 'enrolled',
        PRIMARY KEY (ucid, section_id),
        FOREIGN KEY (ucid) REFERENCES STUDENT() ON DELETE CASCADE,
        FOREIGN KEY (section_id) REFERENCES SECTION() ON DELETE CASCADE )""")

# 10. SCHEDULED_IN (section_id, slot_id)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS SCHEDULED_IN (
        section_id INT, 
        slot_id INT,
        PRIMARY KEY (section_id, slot_id),
        FOREIGN KEY (section_id) REFERENCES SECTION(section_id) ON DELETE CASCADE,
        FOREIGN KEY (slot_id) REFERENCES TIME_SLOT(slot_id) ON DELETE CASCADE )""")

# 11. HELD_IN (section_id, room_number)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS HELD_IN (
        section_id INT, 
        room_number VARCHAR(20),
        PRIMARY KEY (section_id, room_number),
        FOREIGN KEY (section_id) REFERENCES SECTION(section_id) ON DELETE CASCADE,
        FOREIGN KEY (room_number) REFERENCES ROOM(room_number) ON DELETE CASCADE )""")

mydb.commit()
cursor.close()
mydb.close()