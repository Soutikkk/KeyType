from utils import calculate_speed, count_errors

class TypingAgent:
    def evaluate_typing(self, original_text, user_text, start, end):
        speed = calculate_speed(start, end, user_text)
        errors = count_errors(original_text, user_text)
        
        # Calculate accuracy
        original_words = len(original_text.split())
        accuracy = 100
        if original_words > 0:
            correct_words = max(0, original_words - errors)
            accuracy = round((correct_words / original_words) * 100, 2)

        result = {
            "speed": speed,
            "errors": errors,
            "accuracy": accuracy
        }

        return result
