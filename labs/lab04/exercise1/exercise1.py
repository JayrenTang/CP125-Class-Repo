def count_above_average(marks):
    if len(marks) == 0:
        return 0
    else:
        average = sum(marks) / len(marks)
        count = 0
        for item in marks:
            if item > average:
                count+=1
        return count

print(count_above_average([]))