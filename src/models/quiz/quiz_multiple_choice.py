# multiple_choice_quiz.py

from src.models.quiz.quiz import Quiz


class MultipleChoiceQuiz(Quiz):
    """Quiz containing only multiple choice questions."""
    
    def __init__(self, quiz_id, category, num_questions, question_bank):
        """Initialize multiple choice quiz."""
        super().__init__(quiz_id, category, num_questions)
        self.question_bank = question_bank
        self.load_questions(category, num_questions)
    
    def load_questions(self, category, num_questions):
        """Load multiple choice questions from question bank."""
        self.questions = self.question_bank.get_multiple_choice_questions(category, num_questions)
        self.max_score = sum(q.get_points() for q in self.questions)
    
    def get_quiz_type(self):
        """Return quiz type."""
        return "Multiple Choice Quiz"

    def display_instructions(self):
        """
        Display instructions for taking the quiz.

        Returns:
            str: Instructions text
        """
        return ("Answer each multiple choice question by selecting "
                "the letter (A, B, C, D) of your choice.")
