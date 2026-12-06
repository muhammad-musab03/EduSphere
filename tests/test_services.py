"""Basic regression tests for the local classroom data workflows."""
import tempfile
import unittest
from pathlib import Path
from io import StringIO

import config
import database
import student_service
import attendance_service
import quiz_attempt_service


class ClassroomServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.old_path = config.DATABASE_PATH
        config.DATABASE_PATH = Path(self.temp_dir.name) / "test_school.db"
        database.create_tables()

    def tearDown(self):
        config.DATABASE_PATH = self.old_path
        self.temp_dir.cleanup()

    def test_student_and_marks_validation(self):
        student_service.add_student("T001", "Alex Morgan", "Grade 7")
        self.assertEqual(len(student_service.get_all_students()), 1)
        student_service.add_result("T001", "Science", 18, 20)
        result = student_service.get_results("T001")
        self.assertAlmostEqual(float(result.iloc[0]["percentage"]), 90.0)
        with self.assertRaises(ValueError):
            student_service.add_result("T001", "Science", 25, 20)

    def test_csv_import_skips_existing_and_duplicate_rows(self):
        student_service.add_student("T001", "Alex Morgan", "Grade 7")
        csv = StringIO("roll_no,name,class_name,email\nT001,Alex Morgan,Grade 7,\nT002,Jamie Lee,Grade 7,\nT002,Jamie Lee,Grade 7,\n")
        self.assertEqual(student_service.import_students_from_csv(csv), 1)
        self.assertEqual(len(student_service.get_all_students()), 2)

    def test_class_attendance_saves_and_updates(self):
        student_service.add_student("T001", "Alex Morgan", "Grade 7")
        student_service.add_student("T002", "Jamie Lee", "Grade 7")
        attendance_service.mark_class_attendance({"T001": "Present", "T002": "Absent"}, "2026-12-03")
        attendance_service.mark_class_attendance({"T002": "Present"}, "2026-12-03")
        sheet = attendance_service.get_attendance_by_date("2026-12-03")
        statuses = dict(zip(sheet["roll_no"], sheet["status"]))
        self.assertEqual(statuses, {"T001": "Present", "T002": "Present"})
        summary = attendance_service.get_attendance_summary()
        self.assertTrue((summary["attendance_%"] == 100).all())

    def test_attendance_rejects_invalid_status(self):
        with self.assertRaises(ValueError):
            attendance_service.mark_class_attendance({"T001": "Unknown"}, "2026-12-03")

    def test_quiz_attempt_validation_and_save(self):
        student_service.add_student("T001", "Alex Morgan", "Grade 7")
        quiz_attempt_service.save_quiz_attempt("T001", "Science Basics", 4, 5)
        attempts = quiz_attempt_service.get_quiz_attempts("T001")
        self.assertEqual(len(attempts), 1)
        self.assertAlmostEqual(float(attempts.iloc[0]["percentage"]), 80.0)
        with self.assertRaises(ValueError):
            quiz_attempt_service.save_quiz_attempt("T001", "Science Basics", 6, 5)


if __name__ == "__main__":
    unittest.main()
