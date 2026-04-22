# quiz.py

class Quiz:
    """Base quiz class that manages quiz flow and scoring."""
    
    def __init__(self, quiz_id, category, num_questions):
        """Initialize quiz."""
        self.quiz_id = quiz_id
        self.category = category
        self.num_questions = num_questions
        self.current_question_index = 0
        self.score = 0
        self.max_score = 0
        self.questions = []
    
    def load_questions(self, category, num_questions):
        """Load questions for the quiz. To be implemented by subclasses."""
        raise NotImplementedError("Subclasses must implement load_questions()")
    
    def start_quiz(self):
        """Start the quiz."""
        self.current_question_index = 0
        self.score = 0
    
    def get_current_question(self):
        """Get the current question."""
        if self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None
    
    def submit_answer(self, answer):
        """Submit answer and update score."""
        current = self.get_current_question()
        if current and current.check_answer(answer):
            self.score += current.get_points()
            return True
        return False
    
    def next_question(self):
        """Move to next question."""
        self.current_question_index += 1
        return self.get_current_question()
    
    def is_complete(self):
        """Check if quiz is complete."""
        return self.current_question_index >= len(self.questions)
    
    def calculate_score(self):
        """Calculate final score as percentage."""
        if self.max_score == 0:
            return 0
        return int((self.score / self.max_score) * 100)
    
    def get_quiz_type(self):
        """Get quiz type string."""
        return "Generic Quiz"