# question_bank.py

import json
import random
from src.models.quiz.multiple_choice_question import MultipleChoiceQuestion
from src.models.quiz.true_false_question import TrueFalseQuestion


class QuestionBank:
    """Manages all questions and provides filtering/selection methods."""
    
    def __init__(self):
        """Initialize empty question bank."""
        self.all_questions = []
        self.used_question_ids = set()
    
    def load_from_file(self, file_path):
        """Load questions from JSON file."""
        with open(file_path, 'r') as file:
            data = json.load(file)
        
        # Create Question objects from JSON data
        for q_data in data['questions']:
            if q_data['type'] == 'multiple_choice':
                question = MultipleChoiceQuestion(
                    q_data['question_id'],
                    q_data['question_text'],
                    q_data['options'][q_data['correct_index']],
                    q_data['points'],
                    q_data['category'],
                    q_data['options'],
                    q_data['correct_index']
                )
            elif q_data['type'] == 'true_false':
                question = TrueFalseQuestion(
                    q_data['question_id'],
                    q_data['statement'],
                    q_data['is_true'],
                    q_data['points'],
                    q_data['category'],
                    q_data['statement'],
                    q_data['is_true']
                )
            
            self.all_questions.append(question)
    
    def get_multiple_choice_questions(self, category, num):
        """Get multiple choice questions for a category."""
        filtered = [q for q in self.all_questions 
                   if isinstance(q, MultipleChoiceQuestion) 
                   and q.matches_category(category)]
        return self.select_random(filtered, num)
    
    def get_true_false_questions(self, category, num):
        """Get true/false questions for a category."""
        filtered = [q for q in self.all_questions 
                   if isinstance(q, TrueFalseQuestion) 
                   and q.matches_category(category)]
        return self.select_random(filtered, num)
    
    def mark_as_used(self, question_id):
        """Mark question as used."""
        self.used_question_ids.add(question_id)
    
    def filter_by_type(self, question_type):
        """Filter questions by type class."""
        return [q for q in self.all_questions if isinstance(q, question_type)]
    
    def filter_by_category(self, questions, category):
        """Filter questions by category."""
        return [q for q in questions if q.matches_category(category)]
    
    def select_random(self, questions, num):
        """Select random questions from list."""
        available = [q for q in questions if q.question_id not in self.used_question_ids]
        return random.sample(available, min(num, len(available)))
