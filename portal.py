# portal.py
class CoursePortal:
    """Course portal managing deadline locking and submission acceptance."""

    def __init__(self, course_name: str):
        if not isinstance(course_name, str) or not course_name.strip():
            raise ValueError("Course name cannot be empty.")

        self.course_name = course_name.strip()
        self.__is_locked = False

    @property
    def is_locked(self) -> bool:
        return self.__is_locked

    def lock_portal(self) -> None:
        self.__is_locked = True
        print("Deadline passed. Portal locked.")

    def accept_submission(self, student_name: str) -> None:
        if not isinstance(student_name, str) or not student_name.strip():
            raise ValueError("Student name cannot be empty.")

        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")

        print(f"Submission accepted for {student_name.strip()}.")