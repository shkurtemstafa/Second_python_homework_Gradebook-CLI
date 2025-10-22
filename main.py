import argparse
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '.'))
from gradebook.service import GradebookService
from gradebook.validation import parse_grade, parse_student_id, validate_course_code, validate_name, validate_title
from gradebook.logging_config import setup_logging


def setup_cli():
    parser = argparse.ArgumentParser(description="Gradebook CLI")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    add_student_parser = subparsers.add_parser('add-student', help='Add a new student')
    add_student_parser.add_argument('--name', required=True, help='Student name')
    
    add_course_parser = subparsers.add_parser('add-course', help='Add a new course')
    add_course_parser.add_argument('--code', required=True, help='Course code')
    add_course_parser.add_argument('--title', required=True, help='Course title')
    
    enroll_parser = subparsers.add_parser('enroll', help='Enroll a student in a course')
    enroll_parser.add_argument('--student-id', required=True, help='Student ID')
    enroll_parser.add_argument('--course', required=True, help='Course code')
    
    add_grade_parser = subparsers.add_parser('add-grade', help='Add a grade for a student')
    add_grade_parser.add_argument('--student-id', required=True, help='Student ID')
    add_grade_parser.add_argument('--course', required=True, help='Course code')
    add_grade_parser.add_argument('--grade', required=True, help='Grade (0-100)')
    
    list_parser = subparsers.add_parser('list', help='List students, courses, or enrollments')
    list_parser.add_argument('type', choices=['students', 'courses', 'enrollments'])
    list_parser.add_argument('--sort', default='name')
    
    avg_parser = subparsers.add_parser('avg', help='Calculate average grade for a student in a course')
    avg_parser.add_argument('--student-id', required=True, help='Student ID')
    avg_parser.add_argument('--course', required=True, help='Course code')
    
    gpa_parser = subparsers.add_parser('gpa', help='Calculate GPA for a student')
    gpa_parser.add_argument('--student-id', required=True, help='Student ID')
    
    return parser


def handle_add_student(args, service):
    try:
        name = validate_name(args.name)
        student_id = service.add_student(name)
        print(f"Student added with ID: {student_id}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_add_course(args, service):
    try:
        code = validate_course_code(args.code)
        title = validate_title(args.title)
        service.add_course(code, title)
        print(f"Course added: {code} - {title}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_enroll(args, service):
    try:
        student_id = parse_student_id(args.student_id)
        course_code = validate_course_code(args.course)
        service.enroll(student_id, course_code)
        print(f"Student {student_id} enrolled in {course_code}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_add_grade(args, service):
    try:
        student_id = parse_student_id(args.student_id)
        course_code = validate_course_code(args.course)
        grade = parse_grade(args.grade)
        service.add_grade(student_id, course_code, grade)
        print(f"Grade {grade} added for student {student_id} in {course_code}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_list(args, service):
    try:
        if args.type == 'students':
            sort_options = ['name', 'id']
            if args.sort not in sort_options:
                print(f"Sort option must be one of: {', '.join(sort_options)}")
                return
            students = service.list_students(args.sort)
            print(f"\nStudents (sorted by {args.sort}):")
            print("-" * 40)
            for student in students:
                print(f"ID: {student.id:3d} | Name: {student.name}")
            print(f"\nTotal: {len(students)} students")
            
        elif args.type == 'courses':
            sort_options = ['code', 'title']
            if args.sort not in sort_options:
                print(f"Sort option must be one of: {', '.join(sort_options)}")
                return
            courses = service.list_courses(args.sort)
            print(f"\nCourses (sorted by {args.sort}):")
            print("-" * 50)
            for course in courses:
                print(f"Code: {course.code:6s} | Title: {course.title}")
            print(f"\nTotal: {len(courses)} courses")
            
        elif args.type == 'enrollments':
            sort_options = ['student_id', 'course_code', 'student_name']
            if args.sort not in sort_options:
                print(f"Sort option must be one of: {', '.join(sort_options)}")
                return
            enrollments = service.list_enrollments(args.sort)
            print(f"\nEnrollments (sorted by {args.sort}):")
            print("-" * 80)
            for student, course, enrollment in enrollments:
                avg = enrollment.get_average()
                print(f"Student: {student.name:15s} | Course: {course.code:6s} | "
                      f"Grades: {len(enrollment.grades):2d} | Avg: {avg:5.1f}")
            print(f"\nTotal: {len(enrollments)} enrollments")
        
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_avg(args, service):
    try:
        student_id = parse_student_id(args.student_id)
        course_code = validate_course_code(args.course)
        average = service.compute_average(student_id, course_code)
        student = service.students[student_id]
        course = service.courses[course_code]
        enrollment = service.enrollments[(student_id, course_code)]
        print(f"\nAverage for {student.name} in {course.code}:")
        print("-" * 50)
        print(f"Course: {course.code} - {course.title}")
        print(f"Student: {student.name}")
        print(f"Grades: {enrollment.grades}")
        print(f"Average: {average:.2f}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def handle_gpa(args, service):
    try:
        student_id = parse_student_id(args.student_id)
        gpa = service.compute_gpa(student_id)
        student = service.students[student_id]
        student_enrollments = [(service.courses[course_code], enrollment) 
                              for (sid, course_code), enrollment in service.enrollments.items() 
                              if sid == student_id]
        print(f"\nGPA for {student.name}:")
        print("-" * 50)
        print(f"Student: {student.name}")
        print(f"Courses:")
        for course, enrollment in student_enrollments:
            avg = enrollment.get_average()
            print(f"  {course.code}: {avg:.2f}")
        print(f"GPA: {gpa:.2f}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


def main():
    setup_logging()
    parser = setup_cli()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    try:
        service = GradebookService()
    except Exception as e:
        print(f"Error initializing gradebook service: {e}")
        sys.exit(1)
    
    command_handlers = {
        'add-student': handle_add_student,
        'add-course': handle_add_course,
        'enroll': handle_enroll,
        'add-grade': handle_add_grade,
        'list': handle_list,
        'avg': handle_avg,
        'gpa': handle_gpa,
    }
    
    handler = command_handlers.get(args.command)
    if handler:
        handler(args, service)
    else:
        print(f"Unknown command: {args.command}")
        sys.exit(1)


if __name__ == '__main__':
    main()
