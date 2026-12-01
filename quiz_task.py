
from base_task import AcademicTask


class Quiz(AcademicTask):

    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)

        if not isinstance(total_questions, int) or isinstance(total_questions, bool):
            raise TypeError("Total questions must be an integer.")

        if total_questions <= 0:
            raise ValueError("Total questions must be greater than zero.")

        self.__total_questions = total_questions
        self.correct_answers = 0

    def submit_work(self, correct_answers):
        if not isinstance(correct_answers, int) or isinstance(correct_answers, bool):
            raise TypeError("Correct answers must be an integer.")

        if correct_answers < 0 or correct_answers > self.__total_questions:
            raise ValueError("Invalid number of correct answers.")

        self.correct_answers = correct_answers

        print(f"Quiz submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True

        score = (
            self.correct_answers / self.__total_questions
        ) * self.max_points

        return score

    def get_details(self):
        print(f"\n[QUIZ] {self.title}")
        print(f"Max Points: {self.max_points}")
        print(f"Total Questions: {self.__total_questions}")
        print(f"Correct Answers: {self.correct_answers}")
        print(f"Graded: {self.is_graded}")