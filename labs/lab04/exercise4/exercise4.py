def count_votes(votes, num_candidates):
    votes_per_candidate = []

    for i in range(num_candidates):
        count = 0

        for item in votes:
            if item == i+1:
                count+=1

        votes_per_candidate.append(count)

    return votes_per_candidate

def has_majority(votes, num_candidates):
    votes_per_candidate = count_votes(votes, num_candidates)
    total_votes = sum(votes_per_candidate)

    for item in votes_per_candidate:
        if item > total_votes / 2:
            return True

    return False

print(has_majority([2, 2], 4))