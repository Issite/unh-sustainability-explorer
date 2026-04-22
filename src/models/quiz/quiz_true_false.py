from src.models.quiz.quiz import Quiz

class TrueFalseQuiz(Quiz):
    """Quiz containing only true/false questions."""
    
    def __init__(self, quiz_id, category, num_questions, question_bank):
        """Initialize true/false quiz."""
        super().__init__(quiz_id, category, num_questions)
        self.question_bank = question_bank
        self.load_questions(category, num_questions)
    
    def load_questions(self, category, num_questions):
        """Load true/false questions from question bank."""
        self.questions = self.question_bank.get_true_false_questions(category, num_questions)
        self.max_score = sum(q.get_points() for q in self.questions)
    
    def get_quiz_type(self):
        """Return quiz type."""
        return "True/False Quiz"

    def display_instructions(self):
        """
        Display instructions for taking the quiz.

        Returns:
            str: Instructions text
        """
        return "Answer each question with True or False."