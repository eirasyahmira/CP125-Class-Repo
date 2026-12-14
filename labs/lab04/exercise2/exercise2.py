# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    if len(scores) < 3 :
        return 0
    remaining = scores.copy()
    remaining.remove(min(remaining))
    remaining.remove(max(remaining))
    return sum(remaining)/ len(remaining)