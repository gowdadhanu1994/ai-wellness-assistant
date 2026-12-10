def calculate_wellness(sleep, water, steps, exercise):
    score = 0

    # Sleep score
    if sleep >= 7:
        score += 25
    else:
        score += 10

    # Water score
    if water >= 2:
        score += 25
    else:
        score += 10

    # Walking score
    if steps >= 5000:
        score += 25
    else:
        score += 10

    # Exercise score
    if exercise >= 30:
        score += 25
    else:
        score += 10

    if score >= 80:
        status = "Excellent"
    elif score >= 50:
        status = "Good"
    else:
        status = "Needs Improvement"

    return score, status


def wellness_suggestion(sleep, water, steps, exercise):
    suggestions = []

    if sleep < 7:
        suggestions.append("Try to sleep for 7-9 hours.")

    if water < 2:
        suggestions.append("Drink more water.")

    if steps < 5000:
        suggestions.append("Walk more every day.")

    if exercise < 30:
        suggestions.append("Try 30 minutes of exercise.")

    if not suggestions:
        suggestions.append("Great job! Maintain your healthy habits.")

    return suggestions
