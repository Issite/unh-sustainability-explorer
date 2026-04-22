# question.py

class Question:
    """Base class for all question types."""
    
    def __init__(self, question_id, question_text, correct_answer, points, category):
        """Initialize a question."""
        self.question_id = question_id
        self.question_text = question_text
        self.correct_answer = correct_answer
        self.points = points
        self.category = category
    
    def check_answer(self, user_answer):
        """Check if user answer is correct. To be overridden by subclasses."""
        raise NotImplementedError("Subclasses must implement check_answer()")
    
    def display_question(self):
        """Display the question. To be overridden by subclasses."""
        raise NotImplementedError("Subclasses must implement display_question()")
    
    def get_points(self):
        """Return question points."""
        return self.points
    
    def matches_category(self, category):
        """Check if question matches given category."""
        return self.category == category