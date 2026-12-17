# Lab 04 Exercise 2: Judges' Final Score

def calculate_final_score(scores):
    final_score = 0
    if len(scores) >= 3:
        scores.remove(min(scores))
        scores.remove(max(scores))

        final_score = sum(scores) / len(scores)
    return final_score