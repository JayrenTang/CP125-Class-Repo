def count_unique_visitors(saturday_list, sunday_list):
    unique_list = saturday_list + sunday_list
    empty_list = []

    for item in unique_list:
        if item not in empty_list:
            empty_list.append(item)

    return len(empty_list)

print(count_unique_visitors([], []))