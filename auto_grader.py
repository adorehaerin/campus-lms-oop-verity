# auto_grader.py
from collections.abc import Iterable
from student import StudentProfile


class BatchGrader:
    """Polymorphic batch grader for evaluating academic tasks."""

    def process_grades(
        self, assignment_list: Iterable, student_profile: StudentProfile
    ) -> None:
        if not isinstance(student_profile, StudentProfile):
            raise TypeError("student_profile must be a StudentProfile instance.")

        if isinstance(assignment_list, (str, bytes)) or not isinstance(
            assignment_list, Iterable
        ):
            raise TypeError("assignment_list must be an iterable of tasks.")

        print(f"--- Running Auto-Grader for {student_profile.student_name} ---")

        for assignment in assignment_list:
            assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)

        print(
            f"\nFinal Grade Processed! Total Score: "
            f"{student_profile.get_current_score():g}"
        )