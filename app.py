
# University Management System
# Student Registration Module

students = []


def register_student(name, email, registration_no):
    if not name or not email or not registration_no:
        return "All fields are required"

    if "@" not in email:
        return "Invalid email address"

    for student in students:
        if student["registration_no"] == registration_no:
            return "Student already registered"

    student = {
        "name": name,
        "email": email,
        "registration_no": registration_no
    }

    students.append(student)
    return "Student registered successfully"


def get_all_students():
    return students


def find_student(registration_no):
    for student in students:
        if student["registration_no"] == registration_no:
            return student

    return None
