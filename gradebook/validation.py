def parse_grade(grade_str):
    try:
        grade = float(grade_str)
        if not (0 <= grade <= 100):
            raise ValueError("Grade must be between 0 and 100")
        return grade
    except ValueError as e:
        if "could not convert string to float" in str(e):
            raise ValueError("Grade must be a valid number")
        raise


def parse_student_id(student_id_str):
    try:
        student_id = int(student_id_str)
        if student_id <= 0:
            raise ValueError("Student ID must be a positive integer")
        return student_id
    except ValueError as e:
        if "invalid literal for int()" in str(e):
            raise ValueError("Student ID must be a valid integer")
        raise


def validate_course_code(course_code):
    if not course_code or not course_code.strip():
        raise ValueError("Course code cannot be empty")
    return course_code.strip().upper()


def validate_name(name):
    if not name or not name.strip():
        raise ValueError("Name cannot be empty")
    return name.strip()


def validate_title(title):
    if not title or not title.strip():
        raise ValueError("Course title cannot be empty")
    return title.strip()
