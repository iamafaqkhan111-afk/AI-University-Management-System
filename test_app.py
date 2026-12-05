
import pytest
from app import (
    students,
    register_student,
    get_all_students,
    find_student
)


@pytest.fixture(autouse=True)
def clear_students():
    students.clear()


def test_student_registration():
    result = register_student(
        "Ali",
        "ali@gmail.com",
        "BSE-101"
    )
    assert result == "Student registered successfully"


def test_empty_fields():
    result = register_student("", "", "")
    assert result == "All fields are required"


def test_invalid_email():
    result = register_student(
        "Ali",
        "ali123",
        "BSE-102"
    )
    assert result == "Invalid email address"


def test_duplicate_registration():
    register_student("Ali", "ali@gmail.com", "BSE-101")

    result = register_student(
        "Ahmed",
        "ahmed@gmail.com",
        "BSE-101"
    )

    assert result == "Student already registered"


def test_find_student():
    register_student("Ali", "ali@gmail.com", "BSE-101")

    result = find_student("BSE-101")

    assert result is not None
    assert result["name"] == "Ali"


def test_get_all_students():
    register_student("Ali", "ali@gmail.com", "BSE-101")

    result = get_all_students()

    assert len(result) == 1
