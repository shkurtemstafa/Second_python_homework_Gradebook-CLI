class Student:
    """Represents a student in the gradebook system."""
    def __init__(self, student_id, name):
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty")
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("Student ID must be a positive integer")
        self.id = student_id
        self.name = name.strip()
    
    def __str__(self):
        return f"Student({self.id}, '{self.name}')"


class Course:
    """Represents a course in the gradebook system."""
    def __init__(self, code, title):
        if not code or not code.strip():
            raise ValueError("Course code cannot be empty")
        if not title or not title.strip():
            raise ValueError("Course title cannot be empty")
        self.code = code.strip().upper()
        self.title = title.strip()
    
    def __str__(self):
        return f"Course({self.code}, '{self.title}')"


class Enrollment:
    def __init__(self, student_id, course_code, grades=None):
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("Student ID must be a positive integer")
        if not course_code or not course_code.strip():
            raise ValueError("Course code cannot be empty")
        self.student_id = student_id
        self.course_code = course_code.strip().upper()
        self.grades = grades if grades is not None else []
    
    def add_grade(self, grade):
        if not isinstance(grade, (int, float)):
            raise ValueError("Grade must be a number")
        if not (0 <= grade <= 100):
            raise ValueError("Grade must be between 0 and 100")
        self.grades.append(float(grade))
    
    def get_average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
    
    def __str__(self):
        avg = self.get_average()
        return f"Enrollment(student_id={self.student_id}, course_code='{self.course_code}', avg={avg:.2f})"
