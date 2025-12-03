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
    section = Section.query.get(section_id)
    if section and section.room_number:
        room = Room.query.get(section.room_number)
        max_cap_of_room = room.capacity if room else None

    if  max_cap_of_room and new_class_capacity <= max_cap_of_room:
        Course.query.get(section_id).class_capacity = new_class_capacity
        db.session.commit()
        return f"Class capacity of {new_class_capacity} has been updated"
    return f"Class capacity updated failed : {new_class_capacity} is over the maximum capacity {max_cap_of_room} of the room."

def update_course_prerequisites(course_code, new_course_prerequisites):
    courses = services.parse_codes(new_course_prerequisites)
    for course in courses:
        if not Course.query.get(course):
            return "Course does not exist."
    Course.query.get(course_code).prerequisites += new_course_prerequisites
    db.session.commit()
    return f"Course prerequisites updated successfully"

def update_course_antirequisites(course_code, new_course_antirequisites):
    courses = services.parse_codes(new_course_prerequisites)
    for course in courses:
        if not Course.query.get(course):
            return "Course does not exist."
    Course.query.get(course_code).antirequisites += new_course_antirequisites
    db.session.commit()
    return f"Course antirequisites updated successfully"

def update_time_of_section(section_id, start, end, day):
    new_slot_id = Time_slot.query.filter_by(start=start, end=end, day=day).first()
    if not new_slot_id:
        return "Invalid Time Slot"
    Section.query.get(section_id).slot_id = new_slot_id.slot_id
    db.session.commit()
    return "Time slot updated successfully"

def update_room(section_id, new_room):
    room = Room.query.get(new_room)
    if not room:
        return "Invalid Room"
    Section.query.get(section_id).room = new_room
    db.session.commit()
    return "Room updated successfully"

def remove_course_from_course_history(student_id, course_code):
    course = Course.query.filter_by(course_code=course_code).first()
    student = Student.query.filter_by(student_id=student_id).first()
    if not course or not student:
        return "Invalid course code or student"
    course_to_be_removed = Course_history.query.filter_by(student_id=student_id, course_code=course_code).first()
    if not course_to_be_removed:
        return "Course is not in the course history"
    db.session.delete(course_to_be_removed)
    db.session.commit()
    return "Course removed successfully"

def update_grade_in_course_history(student_id, course_code, grade):
    course = Course.query.filter_by(course_code=course_code).first()
    student = Student.query.filter_by(student_id=student_id).first()
    if not course or not student:
        return "Invalid student or course code"
    grades = ['A+', 'A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-', 'F', 'W']
    if grade not in grades:
        return "Invalid Grade"
    course_exists = Course_history.query.filter_by(student_id=student_id, course_code=course_code).first()
    if not course_exists:
        return "Course is not in the course history"
    Course_history.query.filter_by(student_id=student_id, course_code=course_code).grade = grade
    db.session.commit()
    return "Grade updated successfully"
