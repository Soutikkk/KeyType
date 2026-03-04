import time

def calculate_speed(start_time, end_time, user_input):
    total_time = end_time - start_time
    if total_time <= 0:
        return 0
    total_words = len(user_input.split())
    
    # Calculate Words Per Minute (WPM)
    # The original formula calculates words per second. WPM is more standard.
    wps = total_words / total_time
    wpm = wps * 60
    
    return round(wpm, 2)


def count_errors(original, typed):
    error = 0
    original_words = original.split()
    typed_words = typed.split()

    for i in range(len(original_words)):
        try:
            if original_words[i] != typed_words[i]:
                error += 1
        except IndexError:
            error += 1
            
    # Add extra errors if typed more words than original
    if len(typed_words) > len(original_words):
        error += len(typed_words) - len(original_words)

    return error
