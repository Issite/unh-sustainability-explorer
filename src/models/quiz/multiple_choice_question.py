# multiple_choice_question.py

from src.models.quiz.question_base import Question


class MultipleChoiceQuestion(Question):
    """Multiple choice question with options."""
    
    def __init__(self, question_id, question_text, correct_answer, points, category, options, correct_index):
        """Initialize multiple choice question."""
        super().__init__(question_id, question_text, correct_answer, points, category)
        self.options = options  # List of answer options
        self.correct_index = correct_index  # Index of correct answer
    
    def check_answer(self, user_answer):
        """Check if user's answer matches correct answer."""
        return user_answer == self.options[self.correct_index]
    
    def display_question(self):
        """Display question with options."""
        output = f"{self.question_text}\n"
        for i, option in enumerate(self.options):
            output += f"  {chr(65+i)}. {option}\n"  # A, B, C, D...
        return output
    
    def get_options(self):
        """Return list of options."""
        return self.options
    
    def shuffle_options(self):
        """Shuffle options (optional feature)."""
        import random
        random.shuffle(self.options)