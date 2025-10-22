from .models import Student, Course, Enrollment
from .storage import (
    load_data, save_data,
    serialize_students, serialize_courses, serialize_enrollments,
    deserialize_students, deserialize_courses, deserialize_enrollments
)


class GradebookService:
    def __init__(self, data_file="data/gradebook.json"):
        self.data_file = data_file
        self._load_all_data()
    
    def _load_all_data(self):
        try:
            raw_data = load_data(self.data_file)
            self.students = deserialize_students(raw_data.get("students", {}))
            self.courses = deserialize_courses(raw_data.get("courses", {}))
            self.enrollments = deserialize_enrollments(raw_data.get("enrollments", {}))
        except Exception:
            self.students = {}
            self.courses = {}
            self.enrollments = {}
    
    def _save_all_data(self):
        data = {
            "students": serialize_students(self.students),
            "courses": serialize_courses(self.courses),
            "enrollments": serialize_enrollments(self.enrollments)
        }
        save_data(data, self.data_file)
    
    def add_student(self, name):
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty")
        student_id = max(self.students.keys(), default=0) + 1
        student = Student(student_id, name)
        self.students[student_id] = student
        self._save_all_data()
        return student_id
    
    def add_course(self, code, title):
        if not code or not code.strip():
            raise ValueError("Course code cannot be empty")
        if not title or not title.strip():
            raise ValueError("Course title cannot be empty")
        course_code = code.strip().upper()
        if course_code in self.courses:
            raise ValueError(f"Course {course_code} already exists")
        course = Course(course_code, title)
        self.courses[course_code] = course
        self._save_all_data()
    
    def enroll(self, student_id, course_code):
        if student_id not in self.students:
            raise ValueError(f"Student with ID {student_id} does not exist")
        course_code = course_code.strip().upper()
        if course_code not in self.courses:
            raise ValueError(f"Course {course_code} does not exist")
        enrollment_key = (student_id, course_code)
        if enrollment_key in self.enrollments:
            raise ValueError(f"Student {student_id} is already enrolled in {course_code}")
        enrollment = Enrollment(student_id, course_code)
        self.enrollments[enrollment_key] = enrollment
        self._save_all_data()
    
    def add_grade(self, student_id, course_code, grade):
        if student_id not in self.students:
            raise ValueError(f"Student with ID {student_id} does not exist")
        course_code = course_code.strip().upper()
        if course_code not in self.courses:
            raise ValueError(f"Course {course_code} does not exist")
        enrollment_key = (student_id, course_code)
        if enrollment_key not in self.enrollments:
            raise ValueError(f"Student {student_id} is not enrolled in {course_code}")
        self.enrollments[enrollment_key].add_grade(grade)
        self._save_all_data()
    
    def list_students(self, sort_by="name"):
        students = list(self.students.values())
        if sort_by == "name":
            students.sort(key=lambda s: s.name.lower())
        elif sort_by == "id":
            students.sort(key=lambda s: s.id)
        return students
    
    def list_courses(self, sort_by="code"):
        courses = list(self.courses.values())
        if sort_by == "code":
            courses.sort(key=lambda c: c.code)
        elif sort_by == "title":
            courses.sort(key=lambda c: c.title.lower())
        return courses
    
    def list_enrollments(self, sort_by="student_id"):
        enrollment_list = []
        for (student_id, course_code), enrollment in self.enrollments.items():
            student = self.students[student_id]
            course = self.courses[course_code]
            enrollment_list.append((student, course, enrollment))
        if sort_by == "student_id":
            enrollment_list.sort(key=lambda x: x[0].id)
        elif sort_by == "course_code":
            enrollment_list.sort(key=lambda x: x[1].code)
        elif sort_by == "student_name":
            enrollment_list.sort(key=lambda x: x[0].name.lower())
        return enrollment_list
    
    def compute_average(self, student_id, course_code):
        if student_id not in self.students:
            raise ValueError(f"Student with ID {student_id} does not exist")
        course_code = course_code.strip().upper()
        if course_code not in self.courses:
            raise ValueError(f"Course {course_code} does not exist")
        enrollment_key = (student_id, course_code)
        if enrollment_key not in self.enrollments:
            raise ValueError(f"Student {student_id} is not enrolled in {course_code}")
        return self.enrollments[enrollment_key].get_average()
    
    def compute_gpa(self, student_id):
        if student_id not in self.students:
            raise ValueError(f"Student with ID {student_id} does not exist")
        student_enrollments = [enrollment for (sid, _), enrollment in self.enrollments.items() if sid == student_id]
        if not student_enrollments:
            raise ValueError(f"Student {student_id} has no enrollments")
        course_averages = [enrollment.get_average() for enrollment in student_enrollments]
        return sum(course_averages) / len(course_averages)
