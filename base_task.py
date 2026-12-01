from base_task import AcademicTask


class Quiz(AcademicTask):
    """Quiz assignment subclass graded by proportion of correct answers."""

    def __init__(self, title: str, max_points: float, total_questions: int):
        if (
            not isinstance(total_questions, int)
            or isinstance(total_questions, bool)
            or total_questions <= 0
        ):
            raise ValueError("Total questions must be a positive integer.")

        super().__init__(title, max_points)
        self.__total_questions: int = total_questions
        self.correct_answers: int = 0

    @property
    def total_questions(self) -> int:
        return self.__total_questions

    def submit_work(self, correct_answers: int) -> None:
        if not isinstance(correct_answers, int) or isinstance(correct_answers, bool):
            raise ValueError("Correct answers must be an integer.")

        if correct_answers < 0 or correct_answers > self.__total_questions:
            raise ValueError("Invalid number of correct answers.")

        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def grade_work(self) -> float:
        self.is_graded = True
        score = (self.correct_answers / self.__total_questions) * self.max_points
        return float(score)

    def get_details(self) -> None:
        print(
            f"[QUIZ] {self.title} - Max Points: {self.max_points} | "
            f"Score Ratio: {self.correct_answers}/{self.__total_questions} | "
            f"Graded: {self.is_graded}"
        )