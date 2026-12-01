class StudentProfile:
    """Student profile with encapsulated score tracking and validation."""

    def __init__(
        self,
        student_name: str,
        student_id: str,
        max_allowed_points: float | None = None,
    ):
        if not isinstance(student_name, str) or not student_name.strip():
            raise ValueError("Student name cannot be empty.")
        if not isinstance(student_id, str) or not student_id.strip():
            raise ValueError("Student ID cannot be empty.")

        if max_allowed_points is not None:
            if isinstance(max_allowed_points, bool) or not isinstance(
                max_allowed_points, (int, float)
            ):
                raise TypeError("Max allowed points must be a number.")
            if max_allowed_points <= 0:
                raise ValueError("Max allowed points must be greater than zero.")

        self.student_name = student_name.strip()
        self.student_id = student_id.strip()
        self.__total_score: float = 0.0
        self.__max_allowed_points: float | None = (
            float(max_allowed_points) if max_allowed_points is not None else None
        )

    @property
    def max_allowed_points(self) -> float | None:
        return self.__max_allowed_points

    def add_points(self, points_earned: float, max_allowed: float | None = None) -> None:
        if isinstance(points_earned, bool) or not isinstance(points_earned, (int, float)):
            raise TypeError("Points earned must be a valid number.")
        if points_earned < 0:
            raise ValueError("Cannot add negative points!")
<<<<<<< HEAD
        if max_allowed is not None and (self.__total_score + points_earned) > max_allowed:
            raise ValueError(
                f"Cannot exceed maximum allowed points ({max_allowed})."
            )
=======

        effective_cap = max_allowed if max_allowed is not None else self.__max_allowed_points
        if effective_cap is not None:
            if isinstance(effective_cap, bool) or not isinstance(
                effective_cap, (int, float)
            ):
                raise TypeError("Max allowed points must be a number.")
            if (self.__total_score + points_earned) > effective_cap:
                raise ValueError(
                    f"Cannot exceed maximum allowed points ({effective_cap:g})."
                )
>>>>>>> 413bfb69170c6266233b268c3d655c27ab7e04ab

        self.__total_score += float(points_earned)

    def get_current_score(self) -> float:
        return self.__total_score

    def __str__(self) -> str:
<<<<<<< HEAD
        return f"StudentProfile({self.student_id} - {self.student_name}: {self.__total_score:g} pts)"

from student import StudentProfile

student = StudentProfile("Member B", "2026-002")
student.add_points(40, max_allowed=100)
print(student)

try:
    student.add_points(-5, max_allowed=100)
except ValueError as e:
    print("Blocked negative points:", e)

try:
    student.add_points(70, max_allowed=100)
except ValueError as e:
    print("Blocked over-limit points:", e) 
=======
        return (
            f"StudentProfile({self.student_id} - {self.student_name}: "
            f"{self.__total_score:g} pts)"
        )
>>>>>>> 413bfb69170c6266233b268c3d655c27ab7e04ab
