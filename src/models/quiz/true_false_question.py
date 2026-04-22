# true_false_question.py

from src.models.quiz.question_base import Question


class TrueFalseQuestion(Question):
    """True/False question."""
    
    def __init__(self, question_id, question_text, correct_answer, points, category, statement, is_true):
        """Initialize true/false question."""
        super().__init__(question_id, question_text, correct_answer, points, category)
        self.statement = statement
        self.is_true = is_true  # Boolean: True or False
    
    def check_answer(self, user_answer):
        """Check if user's answer is correct."""
        # Convert user answer to boolean
        if isinstance(user_answer, str):
            user_answer = user_answer.lower() in ['true', 't', 'yes', 'y']
        return user_answer == self.is_true
    
    def display_question(self):
        """Display true/false question."""
        return f"{self.statement}\n  True or False?"