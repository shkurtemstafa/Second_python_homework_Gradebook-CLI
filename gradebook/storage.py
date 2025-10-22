import json
import os
from .models import Student, Course, Enrollment


def load_data(file_path="data/gradebook.json"):
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        return {"students": {}, "courses": {}, "enrollments": {}}
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON file format")


def save_data(data, file_path="data/gradebook.json"):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2)


def serialize_students(students):
    return {str(student_id): {"id": student.id, "name": student.name}
            for student_id, student in students.items()}


def serialize_courses(courses):
    return {course_code: {"code": course.code, "title": course.title}
            for course_code, course in courses.items()}


def serialize_enrollments(enrollments):
    return {f"{student_id}_{course_code}": {
                "student_id": enrollment.student_id,
                "course_code": enrollment.course_code,
                "grades": enrollment.grades}
            for (student_id, course_code), enrollment in enrollments.items()}


def deserialize_students(students_data):
    return {student_data["id"]: Student(student_data["id"], student_data["name"])
            for student_data in students_data.values()}


def deserialize_courses(courses_data):
    return {course_data["code"]: Course(course_data["code"], course_data["title"])
            for course_data in courses_data.values()}


def deserialize_enrollments(enrollments_data):
    return {(enrollment_data["student_id"], enrollment_data["course_code"]): 
            Enrollment(enrollment_data["student_id"], enrollment_data["course_code"], enrollment_data["grades"])
            for enrollment_data in enrollments_data.values()}
