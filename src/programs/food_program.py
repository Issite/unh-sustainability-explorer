from src.programs.sustainability_program import SustainabilityProgram

class FoodProgram(SustainabilityProgram):
    """Food & Dining specific sustainability program."""
    
    def __init__(self, program_data):
        """Initialize FoodProgram from JSON data."""
        # Call parent constructor for base attributes
        super().__init__(program_data)
        
        # Food-specific attributes
        self.key_metrics = program_data.get('key_metrics', {})
        self.participation_data = program_data.get('participation_data', {})
        self.environmental_impact = program_data.get('environmental_impact', {})
        self.how_it_works = program_data.get('how_it_works', {})
    
    def get_waste_metrics(self):
        """Return waste-related metrics from key_metrics."""
        return self.key_metrics
    
    def get_local_sourcing_percentage(self):
        """Extract and return local sourcing percentage as float."""
        # Look for percentage in key_metrics
        local_pct = self.key_metrics.get('local_percentage', '')
        
        # Extract number from string like "20-25%"
        if local_pct:
            # Simple extraction: take first number found
            import re
            match = re.search(r'(\d+)', local_pct)
            if match:
                return float(match.group(1))
        return 0.0
    
    def get_environmental_benefits(self):
        """Return list of environmental benefit descriptions."""
        # environmental_impact is a dict, return its values as list
        return list(self.environmental_impact.values())
    
    def calculate_total_impact(self):
        """Calculate total numeric impact from metrics."""
        # This is a placeholder - you'll implement actual calculation
        # For now, just return 0
        return 0.0
    
    def display_detailed(self):
        """Return detailed program information."""
        details = f"""{self.display_summary()}
                    How It Works:
                    {self._format_dict(self.how_it_works)}

                    Key Metrics:
                    {self._format_dict(self.key_metrics)}

                    Environmental Benefits:
                    {self._format_dict(self.environmental_impact)}"""
        return details
    
    def _format_dict(self, d):
        """Helper: format dictionary as readable text."""
        return '\n'.join(f"  - {k}: {v}" for k, v in d.items())