CREATE TABLE IF NOT EXISTS ACCOUNT (
    username VARCHAR(50) PRIMARY KEY NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    mfa VARCHAR(100)
);

INSERT INTO ACCOUNT (username, email, password, mfa) VALUES
('user1', 'user1@email.com', 'user1password', ''),
('user2', 'user2@email.com', 'user2password', ''),
('alex', 'alex@mail.com', 'p4ss_tiger', ''),
('maria', 'maria@outlook.com', 'bluehorse88', ''),
('drake', 'drake@gmail.com', 'stormpass22', ''),
('sierra', 'sierra@yahoo.com', 'rainbow!312', ''),
('neonbyte', 'neonbyte@proton.me', 'matrixroad55', ''),
('emilia', 'emilia@hotmail.com', 'moonleaf001', ''),
('orbitron', 'orbitron@gmail.com', 'sunsetpass42', ''),
('carlos', 'carlos@mail.com', 'crystalfox10', '');

CREATE TABLE IF NOT EXISTS SYSTEM_ADMIN (
    username VARCHAR(50) PRIMARY KEY NOT NULL UNIQUE,
    admin_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    FOREIGN KEY (username) REFERENCES ACCOUNT(username) ON DELETE CASCADE,
    FOREIGN KEY (email) REFERENCES ACCOUNT(email) ON DELETE CASCADE
);

INSERT INTO SYSTEM_ADMIN (username, admin_name, email) VALUES
('user1', 'admin1', 'user1@email.com'),
('user2', 'admin2', 'user2@email.com');

CREATE TABLE IF NOT EXISTS STUDENT (
    username VARCHAR(50) PRIMARY KEY NOT NULL UNIQUE,
    student_id INT NOT NULL UNIQUE,
    name    VARCHAR(100) NOT NULL,
    email   VARCHAR(100) NOT NULL UNIQUE,
    degree  VARCHAR(100) NOT NULL,
    year_of_study INT NOT NULL,
    FOREIGN KEY (username) REFERENCES ACCOUNT(username) ON DELETE CASCADE,
    FOREIGN KEY (email) REFERENCES ACCOUNT(email) ON DELETE CASCADE
);

INSERT INTO STUDENT (username, student_id, name, email, degree, year_of_study) VALUES
('alex', 10110000, 'Alexander Smith', 'alex@mail.com', 'Computer Science', 3),
('maria', 10110001, 'Maria Perez', 'maria@outlook.com', 'Computer Science', 1),
('drake', 10110010, 'Drake Man', 'drake@gmail.com', 'Computer Science', 2),
('sierra', 10110011, 'Sierra Johnson', 'sierra@yahoo.com', 'Computer Science', 4),
('neonbyte', 10110100, 'Neonbyte Lopez', 'neonbyte@proton.me', 'Computer Science', 3),
('emilia', 10110101, 'Emilia Martinez','emilia@hotmail.com', 'Computer Science', 2),
('orbitron', 10110110, 'Orbitron English', 'orbitron@gmail.com', 'Computer Science', 2),
('carlos', 10110111, 'Carlos Prates','carlos@mail.com', 'Computer Science', 1);

CREATE TABLE IF NOT EXISTS COURSE (
    course_code VARCHAR(10) PRIMARY KEY NOT NULL UNIQUE,
    course_name VARCHAR(100) NOT NULL,
    course_description TEXT NOT NULL,
    prerequisite VARCHAR(100) NOT NULL,
    antirequisite VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS ROOM (
    room_number VARCHAR(100) PRIMARY KEY NOT NULL UNIQUE,
    building  VARCHAR(100) NOT NULL,
    capacity  INT NOT NULL
);

CREATE TABLE IF NOT EXISTS TIME_SLOT (
    slot_id INT PRIMARY KEY NOT NULL,
    day VARCHAR(10) NOT NULL,
    time VARCHAR(10) NOT NULL
);

CREATE TABLE IF NOT EXISTS SECTION (
    section_id  INT PRIMARY KEY,
    course_code VARCHAR(10) NOT NULL,
    slot_id INT NOT NULL,
    capacity INT NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    room_number VARCHAR(100) NOT NULL,
    FOREIGN KEY (course_code) REFERENCES COURSE(course_code) ON DELETE CASCADE,
    FOREIGN KEY (slot_id) REFERENCES TIME_SLOT(slot_id),
    FOREIGN KEY (room_number) REFERENCES ROOM(room_number)
);

CREATE TABLE IF NOT EXISTS REGISTERED_IN (
    student_id INT PRIMARY KEY NOT NULL,
    section_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'enrolled' NOT NULL,
    FOREIGN KEY (student_id) REFERENCES STUDENT(student_id) ON DELETE CASCADE,
    FOREIGN KEY (section_id) REFERENCES SECTION(section_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS HELD_IN (
    section_id INT PRIMARY KEY NOT NULL,
    room_number VARCHAR(100) NOT NULL,
    slot_id INT NOT NULL,
    FOREIGN KEY (section_id) REFERENCES SECTION(section_id) ON DELETE CASCADE,
    FOREIGN KEY (room_number) REFERENCES ROOM(room_number),
    FOREIGN KEY (slot_id) REFERENCES TIME_SLOT(slot_id)
);