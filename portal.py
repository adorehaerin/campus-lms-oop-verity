class CoursePortal:
    """Course portal managing submission deadlines via encapsulated lock state."""

    def __init__(self, course_name: str):
        if not course_name or not course_name.strip():
            raise ValueError("Course name cannot be empty.")

        self.course_name = course_name.strip()
        self.__is_locked: bool = False

    @property
    def is_locked(self) -> bool:
        return self.__is_locked

    def lock_portal(self) -> None:
        self.__is_locked = True
        print("Deadline passed. Portal locked.")

    def accept_submission(self, student_name: str) -> None:
        if not student_name or not student_name.strip():
            raise ValueError("Student name cannot be empty.")
        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")

        print(f"Submission accepted for {student_name.strip()}.")