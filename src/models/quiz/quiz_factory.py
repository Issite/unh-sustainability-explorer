# quiz_factory.py

from src.models.quiz.quiz_multiple_choice import MultipleChoiceQuiz
from src.models.quiz.quiz_true_false import TrueFalseQuiz


class QuizFactory:
    """Factory class for creating different types of quizzes."""
    
    def __init__(self, question_bank):
        """Initialize factory with question bank."""
        self.question_bank = question_bank
    
    def create_multiple_choice_quiz(self, category, num_questions):
        """Create a multiple choice quiz."""
        quiz_id = f"MC_{category}_{num_questions}"
        return MultipleChoiceQuiz(quiz_id, category, num_questions, self.question_bank)
    
    def create_true_false_quiz(self, category, num_questions):
        """Create a true/false quiz."""
        quiz_id = f"TF_{category}_{num_questions}"
        return TrueFalseQuiz(quiz_id, category, num_questions, self.question_bank)