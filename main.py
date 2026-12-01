from auto_grader import BatchGrader
from essay_task import Essay
from portal import CoursePortal
from quiz_task import Quiz
from student import StudentProfile


def run_practical_1_checks() -> None:
    print("=== Practical 1: Data Integrity Checks ===")
    student = StudentProfile("Kaiza Timbal", "2026-001", max_allowed_points=100)
    portal = CoursePortal("CS OOP 101")

    # 1. Prove negative points are blocked
    try:
        student.add_points(-5)
    except ValueError as err:
        print(f"Blocked negative points: {err}")

    # 2. Prove portal locks and blocks late submissions
    portal.accept_submission(student.student_name)
    portal.lock_portal()
    try:
        portal.accept_submission(student.student_name)
    except ValueError as err:
        print(f"Blocked locked submission: {err}")


def run_finals_week_simulation() -> None:
    print("\n=== Practical 2: Finals Week Simulation ===")
    student = StudentProfile("Kaiza Timbal", "2026-001")
    portal = CoursePortal("Campus LMS OOP")

    portal.accept_submission(student.student_name)

    quiz_1 = Quiz("OOP Concepts Quiz", max_points=20, total_questions=10)
    quiz_1.submit_work(9)

    quiz_2 = Quiz("Polymorphism & Inheritance Quiz", max_points=20, total_questions=5)
    quiz_2.submit_work(4)

    essay_passing = Essay("Encapsulation Reflection", max_points=25, minimum_words=150)
    essay_passing.submit_work(175)

    essay_short = Essay("Polymorphism Case Study", max_points=25, minimum_words=200)
    essay_short.submit_work(120)

    assignments = [quiz_1, quiz_2, essay_passing, essay_short]

    grader = BatchGrader()
    grader.process_grades(assignments, student)


if __name__ == "__main__":
    run_practical_1_checks()
    run_finals_week_simulation()