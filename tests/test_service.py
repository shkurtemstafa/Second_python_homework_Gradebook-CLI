import unittest
import tempfile
import os
from gradebook.service import GradebookService


class TestGradebookService(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json')
        self.temp_file.close()
        self.service = GradebookService(self.temp_file.name)
    
    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
    
    def test_add_student_success(self):
        student_id = self.service.add_student("John Doe")
        self.assertEqual(student_id, 1)
        self.assertEqual(len(self.service.students), 1)
        self.assertEqual(self.service.students[1].name, "John Doe")
    
    def test_add_student_empty_name(self):
        with self.assertRaises(ValueError):
            self.service.add_student("")
    
    def test_add_grade_success(self):
        student_id = self.service.add_student("John Doe")
        self.service.add_course("CS101", "Introduction to Computer Science")
        self.service.enroll(student_id, "CS101")
        self.service.add_grade(student_id, "CS101", 95.5)
        enrollment_key = (student_id, "CS101")
        enrollment = self.service.enrollments[enrollment_key]
        self.assertEqual(len(enrollment.grades), 1)
        self.assertEqual(enrollment.grades[0], 95.5)
    
    def test_add_grade_invalid_grade(self):
        student_id = self.service.add_student("John Doe")
        self.service.add_course("CS101", "Introduction to Computer Science")
        self.service.enroll(student_id, "CS101")
        with self.assertRaises(ValueError):
            self.service.add_grade(student_id, "CS101", 150)
    
    def test_compute_average_success(self):
        student_id = self.service.add_student("John Doe")
        self.service.add_course("CS101", "Introduction to Computer Science")
        self.service.enroll(student_id, "CS101")
        self.service.add_grade(student_id, "CS101", 80)
        self.service.add_grade(student_id, "CS101", 90)
        average = self.service.compute_average(student_id, "CS101")
        self.assertEqual(average, 85.0)
    
    def test_compute_average_no_grades(self):
        student_id = self.service.add_student("John Doe")
        self.service.add_course("CS101", "Introduction to Computer Science")
        self.service.enroll(student_id, "CS101")
        average = self.service.compute_average(student_id, "CS101")
        self.assertEqual(average, 0.0)


if __name__ == '__main__':
    unittest.main()
