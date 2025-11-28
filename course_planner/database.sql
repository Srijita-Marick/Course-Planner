CREATE TABLE IF NOT EXISTS ACCOUNT (
    username VARCHAR(50) PRIMARY KEY NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    mfa VARCHAR(100)
);

INSERT INTO ACCOUNT (username, email, password, mfa) VALUES
('user1', 'user1@email.com', 'user1password', ''),
('user2', 'user2@email.com', 'user2password', ''),
('alex', 'aungkhantmoeets2@gmail.com', 'p4ss_tiger', ''),
('maria', 'maria@outlook.com', 'bluehorse88', ''),
('drake', 'drake@gmail.com', 'stormpass22', ''),
('sierra', 'sierra@yahoo.com', 'rainbow!312', ''),
('neonbyte', 'neonbyte@proton.me', 'matrixroad55', ''),
('emilia', 'emilia@hotmail.com', 'moonleaf001', ''),
('orbitron', 'orbitron@gmail.com', 'sunsetpass42', ''),
('carlos', 'carlos@mail.com', 'crystalfox10', ''),
('new', 'new@gmail.com', 'new123', ''),
('rossie', 'rosiesparkle033@gmail.com', 'sparklePass99', '');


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
    FOREIGN KEY (email) REFERENCES ACCOUNT(email) ON DELETE CASCADE ON UPDATE CASCADE
);

INSERT INTO STUDENT (username, student_id, name, email, degree, year_of_study) VALUES
('alex', 10110000, 'Alexander Smith', 'aungkhantmoeets2@gmail.com', 'Computer Science', 1),
('maria', 10110001, 'Maria Perez', 'maria@outlook.com', 'Computer Science', 4),
('drake', 10110010, 'Drake Man', 'drake@gmail.com', 'Computer Science', 2),
('sierra', 10110011, 'Sierra Johnson', 'sierra@yahoo.com', 'Computer Science', 3),
('neonbyte', 10110100, 'Neonbyte Lopez', 'neonbyte@proton.me', 'Computer Science', 1),
('emilia', 10110101, 'Emilia Martinez','emilia@hotmail.com', 'Computer Science', 2),
('orbitron', 10110110, 'Orbitron English', 'orbitron@gmail.com', 'Computer Science', 3),
('carlos', 10110111, 'Carlos Prates','carlos@mail.com', 'Computer Science', 1),
('rossie', 10110222, 'Rossie Sparkle', 'rosiesparkle033@gmail.com', 'Computer Science', 1);


CREATE TABLE IF NOT EXISTS COURSE (
    course_code VARCHAR(10) PRIMARY KEY NOT NULL UNIQUE,
    course_name VARCHAR(100) NOT NULL,
    course_description TEXT,
    prerequisite VARCHAR(100),
    antirequisite VARCHAR(100)
);

INSERT INTO COURSE
(course_code, course_name, course_description, prerequisite, antirequisite) VALUES
('MATH225', 'Calculus I', '', '', ''),
('MATH235', 'Linear Algebra', '', 'MATH225', ''),
('COMP201', 'Intro to Python', '', '', 'COMP203'),
('COMP203', 'Intro to Java', '', 'COMP201', 'COMP201'),
('COMP215', 'Discrete Math I', '', '', ''),
('COMP301', 'Data Structures', '', 'COMP203,COMP215', ''),
('COMP315', 'Discrete Math II', '', 'COMP215', ''),
('COMP325', 'Software Engineering', '', 'COMP301', 'COMP425'),
('MATH335', 'Linear Algebra II', '', 'MATH235', ''),
('COMP349', 'Cybersecurity', '', 'COMP201', ''),
('COMP378', 'Artificial Intelligence', '', 'COMP201,MATH235,COMP215', ''),
('COMP425', 'Software Engineering II', '', 'COMP325', 'COMP325'),
('COMP467', 'Database Management', '', 'COMP301,COMP315', ''),
('COMP429', 'Cloud Computing', '', 'COMP301,COMP325', ''),
('COMP404', 'Networks', '', 'COMP301,COMP315', ''),
('COMP489', 'Operating Systems', '', 'COMP301,COMP315', 'COMP478'),
('COMP478', 'Data Structures II', '', 'COMP301,COMP315', 'COMP489'),
('COMP555', 'Viruses & Malwares', '', 'COMP404,COMP349,COMP489', ''),
('COMP505', 'Projects', '', 'COMP425,COMP467', ''),
('COOP500', 'Co-op', '', 'COMP201,COMP203,COMP215', '');

CREATE TABLE IF NOT EXISTS ROOM (
    room_number VARCHAR(100) PRIMARY KEY NOT NULL UNIQUE,
    building  VARCHAR(100) NOT NULL,
    capacity  INT NOT NULL
);

INSERT INTO ROOM (room_number, building, capacity) VALUES
('ABC123','Actual Buddies Commons', '160'),
('CSK223','Comp Sci Kids', '80'),
('NGH142','Nerdy Guys Hall', '120'),
('MMB112','Memorial Building', '250'),
('SUO302','Student Union Office', '50');

CREATE TABLE IF NOT EXISTS TIME_SLOT (
    slot_id INT PRIMARY KEY NOT NULL,
    day VARCHAR(10) NOT NULL,
    start VARCHAR(10) NOT NULL,
    end VARCHAR(10) NOT NULL
);

INSERT INTO TIME_SLOT (slot_id, day, start, end) VALUES
(1, 'MWF', '9:00', '9:50'),
(2, 'MWF', '10:00', '10:50'),
(3, 'MWF', '11:00', '11:50'),
(4, 'MWF', '12:00', '12:50'),
(5, 'MWF', '13:00', '13:50'),
(6, 'MWF', '14:00', '14:50'),
(7, 'MWF', '15:00', '15:50'),
(8, 'TTH', '9:00', '10:15'),
(9, 'TTH', '10:30', '11:45'),
(10, 'TTH', '12:00', '13:15'),
(11, 'TTH', '13:30', '14:45'),
(12, 'TTH', '15:00', '16:15');

CREATE TABLE IF NOT EXISTS COURSE_HISTORY ( -- We can add year and semester later
    student_id INT NOT NULL,
    course_code VARCHAR(10) NOT NULL,
    grade   VARCHAR(10) NOT NULL,
    PRIMARY KEY (student_id, course_code),
    FOREIGN KEY (student_id) REFERENCES STUDENT(student_id),
    FOREIGN KEY (course_code) REFERENCES COURSE(course_code)
);

INSERT INTO COURSE_HISTORY (student_id, course_code, grade) VALUES
(10110000, 'COMP201', 'A'),
(10110000, 'COMP203', 'B+'),
(10110000, 'COMP215', 'A-'),
(10110000, 'COMP301', 'B'),
(10110000, 'COMP315', 'A'),
(10110000, 'COMP325', 'B+'),
(10110000, 'MATH235', 'A'),
(10110000, 'MATH225', 'W'),

(10110001, 'COMP201', 'A-'),
(10110001, 'COMP203', 'B+'),
(10110001, 'COMP215', 'B'),
(10110001, 'COMP301', 'A'),
(10110001, 'COMP325', 'B-'),
(10110001, 'COMP349', 'A'),
(10110001, 'COMP404', 'W'),
(10110001, 'COMP489', 'A-'),

(10110010, 'COMP201', 'A'),
(10110010, 'COMP203', 'A-'),
(10110010, 'COMP215', 'B+'),
(10110010, 'COMP301', 'B'),
(10110010, 'COMP315', 'W'),

(10110011, 'COMP201', 'A'),
(10110011, 'COMP203', 'B+'),
(10110011, 'COMP215', 'A-'),
(10110011, 'COMP301', 'A'),
(10110011, 'COMP315', 'B'),

(10110100, 'COMP201', 'A'),

(10110101, 'COMP201', 'A-'),
(10110101, 'COMP203', 'B'),
(10110101, 'COMP215', 'A'),
(10110101, 'COMP301', 'W'),

(10110110, 'COMP201', 'B'),
(10110110, 'COMP203', 'A'),
(10110110, 'COMP215', 'B+'),
(10110110, 'COMP301', 'A-'),
(10110110, 'COMP325', 'A'),

(10110111, 'COMP201', 'A'),
(10110111, 'COMP203', 'B'),
(10110111, 'COMP215', 'A-'),
(10110111, 'COMP301', 'B+'),
(10110111, 'COMP325', 'A'),
(10110111, 'MATH235', 'A-'),

(10110222, 'COMP201', 'A'),
(10110222, 'COMP203', 'A-');


CREATE TABLE IF NOT EXISTS SECTION (
    section_id  INT PRIMARY KEY,
    course_code VARCHAR(10) NOT NULL,
    slot_id INT NOT NULL,
    capacity INT NOT NULL,
    current_student_number INT NOT NULL,
    instructor VARCHAR(100) NOT NULL,
    room_number VARCHAR(100) NOT NULL,
    FOREIGN KEY (course_code) REFERENCES COURSE(course_code) ON DELETE CASCADE,
    FOREIGN KEY (slot_id) REFERENCES TIME_SLOT(slot_id),
    FOREIGN KEY (room_number) REFERENCES ROOM(room_number)
);

INSERT INTO SECTION (section_id, course_code, slot_id, capacity, current_student_number, instructor, room_number) VALUES -- Can add Tutorial later
(1, 'MATH225', 1, 160, 100,'Dr. Newton', 'ABC123'),
(2, 'MATH225', 8, 80, 75,'Dr. Lambert', 'CSK223'),
(3, 'MATH235', 2, 120, 108,'Dr. Euler', 'NGH142'),
(4, 'MATH235', 9, 160, 140,'Dr. Hilbert', 'ABC123'),
(5, 'COMP201', 1, 50, 49,'Prof. Ada', 'SUO302'),         -- CONFLICT with MATH225 Slot 1
(6, 'COMP201', 10, 250, 225,'Prof. Grace', 'MMB112'),
(7, 'COMP203', 2, 80, 30,'Prof. Turing', 'CSK223'),       -- CONFLICT with MATH235 Slot 2
(8, 'COMP203', 11, 120, 97, 'Prof. Hopper', 'NGH142'),
(9, 'COMP215', 3, 250, 238, 'Prof. Shannon', 'MMB112'),
(10, 'COMP215', 12, 160, 160, 'Prof. Knuth', 'ABC123'),
(11, 'COMP301', 3, 80, 80,'Prof. Linus', 'CSK223'),       -- CONFLICT with COMP215 Slot 3
(12, 'COMP301', 9, 120, 110,'Prof. Lovelace', 'NGH142'),   -- CONFLICT with MATH235 Slot 9
(13, 'COMP315', 4, 250, 210, 'Dr. Chomsky', 'MMB112'),
(14, 'COMP315', 8, 160, 120,'Dr. Hamming', 'ABC123'),
(15, 'COMP325', 5, 80, 70,'Dr. Brooks', 'CSK223'),
(16, 'COMP325', 10, 250, 236,'Dr. Beck', 'MMB112'),
(17, 'MATH335', 5, 120, 113, 'Dr. Gauss', 'NGH142'),       -- CONFLICT with COMP325 Slot 5
(18, 'MATH335', 11, 80,70, 'Dr. Pascal', 'CSK223'),
(19, 'COMP349', 6, 160, 130,'Dr. Schneier', 'ABC123'),
(20, 'COMP378', 6, 120, 114,'Dr. LeCun', 'NGH142'),        -- SLOT CONFLICT w/ COMP349
(21, 'COMP425', 7, 250, 239, 'Dr. Sommerville', 'MMB112'),
(22, 'COMP467', 12, 120, 83,'Dr. Date', 'NGH142'),        -- CONFLICT with COMP215 Slot 12
(23, 'COMP429', 4, 50, 20,'Dr. Bezos', 'SUO302'),         -- CONFLICT with COMP315 Slot 4
(24, 'COMP404', 2, 160, 140,'Dr. Cerf', 'ABC123'),         -- CONFLICT with COMP203 Slot 2
(25, 'COMP489', 10, 120, 80, 'Dr. Torvalds', 'NGH142'),    -- CONFLICT with COMP201 Slot 10
(26, 'COMP478', 3, 250, 230,'Dr. Patterson', 'MMB112'),    -- CONFLICT with COMP215 & COMP301 Slot 3
(27, 'COMP555', 11, 250, 224,'Dr. Stallman', 'MMB112');    -- CONFLICT with COMP203 & MATH335 Slot 11

CREATE TABLE REGISTERED_IN (
    student_id INT NOT NULL,
    section_id INT NOT NULL,
    status VARCHAR(20) DEFAULT 'enrolled',
    PRIMARY KEY (student_id, section_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id),
    FOREIGN KEY (section_id) REFERENCES section(section_id)
);

INSERT INTO REGISTERED_IN (student_id, section_id, status) VALUES -- Can add year and semester later
(10110000, 1, 'enrolled'),
(10110000, 6, 'enrolled'),
(10110000, 9, 'enrolled'),

(10110001, 21, 'enrolled'),
(10110001, 24, 'enrolled'),
(10110001, 27, 'waitlisted'),

(10110010, 13, 'enrolled'),
(10110010, 15, 'enrolled'),
(10110010, 19, 'enrolled'),
(10110010, 2, 'enrolled'),
(10110010, 6, 'enrolled'),
(10110010, 21, 'waitlisted'),

(10110011, 24, 'enrolled'),
(10110011, 22, 'enrolled'),
(10110011, 26, 'enrolled'),

(10110100, 3, 'enrolled'),
(10110100, 7, 'enrolled'),
(10110100, 10, 'enrolled'),

(10110101, 11, 'enrolled'),
(10110101, 16, 'enrolled'),
(10110101, 20, 'enrolled'),
(10110101, 24, 'waitlisted'),

(10110110, 23, 'enrolled'),
(10110110, 25, 'enrolled'),
(10110110, 26, 'enrolled'),

(10110111, 14, 'enrolled'),
(10110111, 18, 'enrolled'),
(10110111, 19, 'enrolled'),
(10110111, 21, 'waitlisted'),

(10110222, 5, 'enrolled'),
(10110222, 8, 'enrolled'),
(10110222, 12, 'enrolled'),

(11311311, 1, 'enrolled'),
(11311311, 6, 'enrolled'),
(11311311, 9, 'enrolled'),
(11311311, 13, 'enrolled'),
(11311311, 15, 'enrolled'),
(11311311, 19, 'enrolled'),
(11311311, 21, 'enrolled'),
(11311311, 24, 'enrolled'),
(11311311, 26, 'enrolled'),
(11311311, 27, 'waitlisted');

CREATE TABLE IF NOT EXISTS HELD_IN (
    section_id INT PRIMARY KEY NOT NULL,
    room_number VARCHAR(100) NOT NULL,
    slot_id INT NOT NULL,
    FOREIGN KEY (section_id) REFERENCES SECTION(section_id) ON DELETE CASCADE,
    FOREIGN KEY (room_number) REFERENCES ROOM(room_number),
    FOREIGN KEY (slot_id) REFERENCES TIME_SLOT(slot_id)
);

INSERT INTO HELD_IN (section_id, room_number, slot_id) VALUES
(1, 'ABC123', 1),
(2, 'CSK223', 8),
(3, 'NGH142', 2),
(4, 'ABC123', 9),
(5, 'SUO302', 1),
(6, 'MMB112', 10),
(7, 'CSK223', 2),
(8, 'NGH142', 11),
(9, 'MMB112', 3),
(10, 'ABC123', 12),
(11, 'CSK223', 3),
(12, 'NGH142', 9),
(13, 'MMB112', 4),
(14, 'ABC123', 8),
(15, 'CSK223', 5),
(16, 'MMB112', 10),
(17, 'NGH142', 5),
(18, 'CSK223', 11),
(19, 'ABC123', 6),
(20, 'NGH142', 6),
(21, 'MMB112', 7),
(22, 'NGH142', 12),
(23, 'SUO302', 4),
(24, 'ABC123', 2),
(25, 'NGH142', 10),
(26, 'MMB112', 3),
(27, 'MMB112', 11);
