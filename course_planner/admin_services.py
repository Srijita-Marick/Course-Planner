from course_planner.model import (db, Course, Section, Time_slot, Room, Course_history, Student)
import course_planner.services as services

def remove_student_from_course(student_id, section_id):
    return services.drop_course(student_id, section_id)

def add_student_to_course(student_id, section_id):
    return services.add_course(student_id, section_id)

def swap_section_for_student(student_id, old_section_id, new_section_id):
    return None

def swap_two_students(s1, s2, s1_section_id, s2_section_id):
    services.drop_course(s1, s1_section_id)
    services.drop_course(s2, s2_section_id)
    services.add_course(s1, s2_section_id)
    services.add_course(s2, s1_section_id)
    return f"Sections of {s1} and {s2} have been swapped"

def update_class_capacity(section_id, new_class_capacity):
    Course.query.get(section_id).class_capacity = new_class_capacity
    db.session.commit()

def update_course_prerequisites(section_id, new_course_prerequisites):
    Course.query.get(section_id).prerequisites = new_course_prerequisites
    db.session.commit()

def update_course_antirequisites(section_id, new_course_antirequisites):
    Course.query.get(section_id).antirequisites = new_course_antirequisites
    db.session.commit()

def update_time_of_section(section_id, start, end, day):
    new_slot_id = Time_slot.query.filter_by(start=start, end=end, day=day).first().slot_id
    if not new_slot_id:
        return "Invalid Time Slot"
    Section.query.get(section_id).slot_id = new_slot_id
    db.session.commit()

def update_room(section_id, new_room):
    room = Room.query.get(room_number=new_room)
    if not room:
        return "Invalid Room"
    Section.query.get(section_id).room = new_room
    db.session.commit()

def remove_course_from_course_history(student_id, course_code):
    course = Course.query.get(course_code)
    student_id = Student.query.get(student_id)
    if not course or not student_id:
        return "Invalid student or course code"
    course_to_be_removed = Course_history.query.filter_by(student_id=student_id, course_code=course_code).first()
    if not course_to_be_removed:
        return "Course is not in the list"
    db.session.delete(course_to_be_removed)
    db.session.commit()

def update_grade_in_course_history(student_id, course_code, grade):
    course = Course.query.get(course_code)
    student_id = Student.query.get(student_id)
    if not course or not student_id:
        return "Invalid student or course code"
    grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-', 'F', 'W']
    if grade not in grades:
        return "Invalid Grade"
    Course_history.query.filter_by(student_id=student_id, course_code=course_code).grade = grade
    db.session.commit()
