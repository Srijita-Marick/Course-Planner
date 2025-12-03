from course_planner.model import (db,SystemAdmin, Account, Student, Course, Section, Course_history, Time_slot, Room, Registered_in)
import smtplib
from email.mime.text import MIMEText
import random
from werkzeug.security import generate_password_hash, check_password_hash


# SystemAdmin
def create_system_admin(admin_name, email, role = 'admin'):
    admin = SystemAdmin(admin_name=admin_name, email=email, role=role)
    db.session.add(admin)
    db.session.commit()
    return admin

def get_system_admin_by_username(username):
    return SystemAdmin.query.filter_by(username=username).first()

# Account
def create_account(username, email, password, mfa=''):
    hashed_password = generate_password_hash(password)

    if get_account_by_username(username) or get_account_by_email(email):
        return None

    account = Account(username=username, email=email,password=hashed_password, mfa=mfa)
    db.session.add(account)
    db.session.commit()
    return account

def get_account_by_username(username):
    return Account.query.filter_by(username=username).first()

def get_account_by_email(email):
    return Account.query.filter_by(email=email).first()

def login_account(username, password):
    account = get_account_by_username(username)
    if account and check_password_hash(account.password, password):
        return account
    return None

def get_2fa_code(email):
    code = random.randint(100000, 999999)

    sender_email = "noreply.courseplannermailman@gmail.com"
    receiver_email = email
    subject = "Two-Factor Authentication Code"
    body = f"Please use the authentification code  {code} . Do not share the code with others."
    password = 'cbfqnyedveeousli'

    message = MIMEText(body, "plain")
    message["Subject"] = subject
    message["From"] = sender_email
    message["To"] = receiver_email

    smtp = smtplib.SMTP('smtp.gmail.com', 587)
    smtp.starttls()
    smtp.login(sender_email, password)
    smtp.sendmail(sender_email, receiver_email, message.as_string())
    smtp.quit()
    return code

def reset_account_password_by_username(username, new_password):
    account = get_account_by_username(username)
    if account:
        account.password = generate_password_hash(new_password)
        db.session.commit()
        return account
    return None

def reset_account_password_by_email(email, new_password):
    account = get_account_by_email(email)
    if account:
        account.password = generate_password_hash(new_password)
        db.session.commit()
        return account
    return None

def change_account_email_by_username(username, new_email):
    account = get_account_by_username(username)
    if account:
        if not get_account_by_email(new_email):
            account.email = new_email
            db.session.commit()
            return account
    return None

# Student
def create_student(username, name, email, degree, year_of_study):
    new_id = get_next_student_id()
    student = Student(username=username, student_id=new_id, name=name, email=email, degree=degree, year_of_study=year_of_study)
    db.session.add(student)
    db.session.commit()
    return student

def get_student_by_username(username):
    return Student.query.filter_by(username=username).first()


def get_next_student_id():
    # find max existing student_id and increment
    max_id = db.session.query(db.func.max(Student.student_id)).scalar()
    if not max_id:
        return 10110000
    return int(max_id) + 1

def get_student_by_id(student_id):
    return Student.query.filter_by(student_id=student_id).first()

def get_student_name(student_id):
    student = get_student_by_id(student_id)
    return student.name if student else None

def get_student_ucid(student_id):
    student = get_student_by_id(student_id)
    return student

def change_student_name_by_username(username, new_name):
    student = get_student_by_username(username)
    if student:
        student.name = new_name
        db.session.commit()
        return student
    return None

def change_student_degree_by_username(username, new_degree):
    student = get_student_by_username(username)
    if student:
        student.degree = new_degree
        db.session.commit()
        return student
    return None

def change_student_year_by_username(username, new_year):
    student = get_student_by_username(username)
    if student:
        student.year = new_year
        db.session.commit()
        return student
    return None

# Course
def create_course(course_code, course_name, course_description=None, prerequisite=None, antirequisite=None):
    course = Course(course_code=course_code, course_name=course_name, course_description=course_description, 
                    prerequisite=prerequisite, antirequisite=antirequisite)
    db.session.add(course)
    db.session.commit()
    return course

def get_course_by_code(course_code):
    return Course.query.filter_by(course_code=course_code).first()
  
def get_course_by_name(name_substring):
    # basic search by name
    return Course.query.filter(Course.course_name.ilike(f"%{name_substring}%")).all()

def get_all_courses():
    return Course.query.all()

# Section
def create_section(section_id, course_code, slot_id, capacity, instructor, room_number):
    section = Section(section_id=section_id, course_code=course_code, slot_id=slot_id, capacity=capacity, instructor=instructor, room_number=room_number)
    db.session.add(section)
    db.session.commit()
    return section

def get_section_by_id(section_id):
    return Section.query.filter_by(section_id=section_id).first()

def get_sections_by_course_code(course_code):
    return Section.query.filter_by(course_code=course_code).all()

def get_courses_taken(student_id):
    return Course_history.query.filter_by(student_id=student_id).all()

def get_roadmap(student_id, concentration):
    def get_not_taken_prereqs(course_code):
        if course_code == '':
            return

        course = Course.query.filter_by(course_code=course_code).first()
        if not course:
            return
        prereqs = course.prerequisite
        parsed_prereqs = parse_codes(prereqs)
        for prereq in parsed_prereqs:
            get_not_taken_prereqs(prereq)
            if prereq != '' and not student_taken_or_enrolled_course(student_id, prereq) and prereq not in course_list_to_take:
                course_list_to_take.append(prereq)

    streams = {
        'Cybersecurity' : ['COMP349', 'COMP404', 'COMP489', 'COMP555'],
        'Artificial Intelligence' : ['COMP378', 'COMP505'],
        'Cloud Computing' : ['COMP429', 'COMP404', 'COMP505']
    }
    course_list_to_take = []

    required_courses = streams[concentration]
    for course in required_courses:
        course_list_to_take.append(course)
        get_not_taken_prereqs(course)
    return sorted(course_list_to_take)

def get_time_slot_by_id(slot_id):
    return Time_slot.query.filter_by(slot_id=slot_id).first()

def get_waitlist_count_for_section(section_id):
    return Registered_in.query.filter_by(section_id=section_id, status='waitlisted').count()

#Helper 
def parse_codes(value: str) -> list[str]:
    if not value:
        return []
    return [code.strip() for code in value.split(",") if code.strip()]

# check prerequisites
def student_taken_or_enrolled_course(student_id, course_code):
    #1 If student has taken the course in past
    history =  (Course_history.query.filter_by(student_id=student_id, course_code=course_code)
                .filter(Course_history.grade != 'W').first()
    )
    if history:
        return True
    
    #2  if student is currently enrolled in the course  
    current = (db.session.query(Registered_in).join(Section, Registered_in.section_id == Section.section_id) 
               .filter(Registered_in.student_id == student_id, Section.course_code == course_code, Registered_in.status == 'enrolled').first()
    )
    if current:
        return True
    
    return False

def student_taken(student_id, course_code):
    history =  (Course_history.query.filter_by(student_id=student_id, course_code=course_code)
                .filter(Course_history.grade != 'W').first()
    )
    if history:
        return True
    return False

# add course
def add_course(student_id, section_id):
    section = get_section_by_id(section_id)
    if not section:
        return "Section does not exist."
    
    course = get_course_by_code(section.course_code)
    if not course:
        return "Course does not exist."

    if student_taken_or_enrolled_course(student_id, course.course_code):
        return "Course already enrolled."

    prerequisite_codes = parse_codes(course.prerequisite)
    for pre_code in prerequisite_codes:
        if not student_taken(student_id, pre_code):
            return f"Prerequisite {pre_code} not satisfied."
        
    antirequisite_codes = parse_codes(course.antirequisite)
    for anti_code in antirequisite_codes:
        if student_taken_or_enrolled_course(student_id, anti_code):
            return f"Antirequisite {anti_code} already enrolled."

    if Registered_in.query.filter_by(student_id=student_id).count()==5:
        return "Maximum amount of courses reached. Cannot enroll"

    existing = Registered_in.query.filter_by(student_id=student_id, section_id=section_id).first()
    if existing:
        return "Student already registered in this section"
    
    enrolled_sections = (db.session.query(Section).join(Registered_in, Registered_in.section_id == Section.section_id)
        .filter(
            Registered_in.student_id == student_id,
            Registered_in.status == "enrolled"
        ).all())
    
    for sec in enrolled_sections:
        if sec.slot_id == section.slot_id:
            return f"Time conflict with section {sec.section_id}."
        
    if section.current_student_number < section.capacity:
        status = "enrolled"
        msg = "Student successfully enrolled in the course."
    else:
        # No more seats; offer waitlist if student has fewer than 2 waitlists total
        waitlisted_count = Registered_in.query.filter_by(student_id=student_id, status='waitlisted').count()
        if waitlisted_count >= 2:
            return "Wailist is full. Cannot enroll."
        status = "waitlisted"
        msg = "Student has been waitlisted."

    registration = Registered_in(student_id=student_id, section_id=section_id, status=status)
    db.session.add(registration)
    # adjust section count if we actually enrolled
    if status == 'enrolled':
        section.current_student_number += 1
        db.session.add(section)
    db.session.commit()
    return msg

# drop course
def drop_course(student_id, section_id):
    registration = Registered_in.query.filter_by(student_id=student_id, section_id=section_id).first()
    if not registration:
        return "Student is not registered in this section."

    # decrement the section current_student_number if it was enrolled
    if registration.status == 'enrolled':
        section = Section.query.filter_by(section_id=section_id).first()
        if section and section.current_student_number > 0:
            section.current_student_number -= 1
            db.session.add(section)
    db.session.delete(registration)
    db.session.commit()
    return "Course successfully dropped."

# withdraw course
def withdraw_course(student_id, section_id):
    registration = Registered_in.query.filter_by(student_id=student_id, section_id=section_id).first()
    if not registration:
        return "Student is not registered in this section."

    section = Section.query.filter_by(section_id=section_id).first()
    if not section:
        return "Section does not exist."

    course_code = section.course_code

    history = Course_history.query.filter_by(student_id=student_id, course_code=course_code).first()

    if history:
        history.grade = "W"
    else:
        history = Course_history(student_id=student_id, course_code=course_code, grade="W")
        db.session.add(history)

    if registration.status == 'enrolled':
        section = Section.query.filter_by(section_id=section_id).first()
        if section and section.current_student_number > 0:
            section.current_student_number -= 1
            db.session.add(section)
    db.session.delete(registration)
    db.session.commit()
    return "Course successfully withdrawn."

# swap course
def swap_course(student_id, old_section_id, new_section_id):
    
    if old_section_id == new_section_id:
        return "Old and new section IDs cannot be the same."
    
    old_registration = Registered_in.query.filter_by(student_id=student_id,section_id=old_section_id).first()
    if not old_registration:
        return "Student is not registered in the old section."

    msg = add_course(student_id=student_id, section_id=new_section_id)

    if not msg.startswith("Student"):
        return f"Swap failed: {msg}"

    old_section = get_section_by_id(old_section_id)
    if old_registration.status == "enrolled" and old_section.current_student_number > 0:
        old_section.current_student_number -= 1

    db.session.delete(old_registration)
    db.session.commit()
    return f"Swap successful: {msg}"


def create_list_of_enrolled_courses(student_id):
    result = (
        db.session.query(
            Course.course_name,
            Course.course_description,
            Course.prerequisite,
            Course.antirequisite,
            Section.course_code,
            Section.instructor,
            Section.room_number,
            Section.capacity,
            Section.current_student_number,
            Registered_in.section_id,
            Time_slot.day,
            Time_slot.start,
            Time_slot.end
        )
        .join(Section, Registered_in.section_id==Section.section_id)
        .join(Course, Section.course_code==Course.course_code)
        .join(Time_slot, Section.slot_id==Time_slot.slot_id)
        .filter(Registered_in.student_id==student_id)
        .filter(Registered_in.status=='enrolled')
        .all()
    )
    return result

def create_list_of_waitlisted_courses(student_id):
    result = (
        db.session.query(
            Course.course_name,
            Course.course_description,
            Course.prerequisite,
            Course.antirequisite,
            Section.course_code,
            Section.instructor,
            Section.room_number,
            Section.capacity,
            Section.current_student_number,
            Registered_in.section_id,
            Time_slot.day,
            Time_slot.start,
            Time_slot.end
        )
        .join(Section, Registered_in.section_id==Section.section_id)
        .join(Course, Section.course_code==Course.course_code)
        .join(Time_slot, Section.slot_id==Time_slot.slot_id)
        .filter(Registered_in.student_id==student_id)
        .filter(Registered_in.status=='waitlisted')
        .all()
    )
    return result


def get_all_course_sections(query: str | None = None):
    q = (
        db.session.query(Section, Course, Time_slot)
        .join(Course, Section.course_code == Course.course_code)
        .join(Time_slot, Section.slot_id == Time_slot.slot_id)
        .distinct()
    )
    if query:
        sq = f"%{query}%"
        q = q.filter(
            (Course.course_name.ilike(sq)) |
            (Course.course_code.ilike(sq)) |
            (Section.instructor.ilike(sq)) |
            (Course.course_description.ilike(sq))
        )
    rows = q.all()
    sections = []
    for sec, course, slot in rows:
        waitlist_count = Registered_in.query.filter_by(section_id=sec.section_id, status='waitlisted').count()
        remaining = sec.capacity - sec.current_student_number
        enrollment_open = remaining > 0
        sections.append({
            "section_id": sec.section_id,
            "course_name": course.course_name,
            "course_code": course.course_code,
            "prerequisite": course.prerequisite,
            "antirequisite": course.antirequisite,
            "description": course.course_description,
            "instructor": sec.instructor,
            "room_number": sec.room_number,
            "day": slot.day,
            "start": slot.start,
            "end": slot.end,
            "capacity": sec.capacity,
            "current_student_number": sec.current_student_number,
            "remaining": remaining,
            "enrollment_open": enrollment_open,
            "waitlist_count": waitlist_count,
        })
    return sections

