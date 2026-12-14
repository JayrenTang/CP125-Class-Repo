def calculate_final_score(scores):
    if len(scores) < 3:
        return 0

    scores.remove(min(scores))
    scores.remove(max(scores))

    return sum(scores) / len(scores)

print(calculate_final_score([8, 9]))