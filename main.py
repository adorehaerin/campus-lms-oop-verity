# main.py
from base_task import AcademicTask
from portal import CoursePortal
from student import StudentProfile


class SampleTask(AcademicTask):
    """Minimal concrete task for Practical 1 integration testing."""

    def submit_work(self) -> None:
        print(f"Work submitted for '{self.title}'.")

    def grade_work(self) -> float:
        return self.max_points

    def get_details(self) -> str:
        return f"[TASK] {self.title} (Max: {self.max_points:g}, Graded: {self.is_graded})"


def main() -> None:
    print("=== 1. Abstraction Check (AcademicTask) ===")
    try:
        AcademicTask("Abstract Test", 50)  # type: ignore[abstract]
    except TypeError as e:
        print("Blocked direct instantiation of abstract class:", e)

    task = SampleTask("OOP Lab 1", 50)
    print(task.get_details())
    task.submit_work()

    print("\n=== 2. Encapsulation Check (StudentProfile) ===")
    student = StudentProfile("Kaiza Timbal", "2026-001")
    student.add_points(35, max_allowed=100)
    print("After valid points:", student, "| Current score:", student.get_current_score())

    try:
        student.add_points(-5, max_allowed=100)
    except ValueError as e:
        print("Blocked negative points:", e)

    try:
        student.add_points(70, max_allowed=100)
    except ValueError as e:
        print("Blocked exceeding max allowed points:", e)

    print("Has public 'total_score' attribute?", hasattr(student, "total_score"))

    print("\n=== 3. Portal Deadline & Submission Check (CoursePortal) ===")
    portal = CoursePortal("CS OOP Practicals")
    portal.accept_submission(student.student_name)

    portal.lock_portal()

    try:
        portal.accept_submission(student.student_name)
    except ValueError as e:
        print("Blocked post-deadline submission:", e)


if __name__ == "__main__":
    main()