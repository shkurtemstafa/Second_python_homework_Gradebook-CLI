import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from gradebook.service import GradebookService
from gradebook.logging_config import setup_logging


def create_sample_data():
    print("Creating sample data...")
    service = GradebookService()
    service.students.clear()
    service.courses.clear()
    service.enrollments.clear()
    
    print("Adding courses...")
    courses_data = [
        ("CS101", "Introduction to Computer Science"),
        ("MATH101", "Calculus I")
    ]
    
    for code, title in courses_data:
        service.add_course(code, title)
        print(f"Added course: {code} - {title}")
    
    print("\nAdding students...")
    students_data = ["Alice Johnson", "Bob Smith", "Charlie Brown"]
    student_ids = []
    
    for name in students_data:
        student_id = service.add_student(name)
        student_ids.append(student_id)
        print(f"Added student: {name} (ID: {student_id})")
    
    print("\nCreating enrollments...")
    enrollments_data = [
        (1, "CS101"),
        (1, "MATH101"),
        (2, "CS101"),
        (3, "MATH101")
    ]
    
    for student_id, course_code in enrollments_data:
        service.enroll(student_id, course_code)
        student_name = service.students[student_id].name
        print(f"Enrolled {student_name} in {course_code}")
    
    print("\nAdding grades...")
    grades_data = [
        (1, "CS101", [85, 92, 88]),
        (1, "MATH101", [78, 85, 82]),
        (2, "CS101", [92, 88, 95]),
        (3, "MATH101", [88, 91, 87])
    ]
    
    for student_id, course_code, grades in grades_data:
        student_name = service.students[student_id].name
        for grade in grades:
            service.add_grade(student_id, course_code, grade)
        avg = service.compute_average(student_id, course_code)
        print(f"Added grades for {student_name} in {course_code} (avg: {avg:.1f})")
    
    service._save_all_data()
    print(f"\nSample data created successfully!")
    print(f"Students: {len(service.students)}")
    print(f"Courses: {len(service.courses)}")
    print(f"Enrollments: {len(service.enrollments)}")


def main():
    setup_logging()
    try:
        create_sample_data()
    except Exception as e:
        print(f"Error creating sample data: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
