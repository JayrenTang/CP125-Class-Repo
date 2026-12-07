temps_list = [25, 27, 29, 28, 30, 32, 31]

def has_warming_trend(temps_list):

    for i in range(len(temps_list) - 2):
        if temps_list[i + 1] > temps_list[i] and temps_list[i + 2] > temps_list[i + 1]:
            return True

    return False

print(has_warming_trend(temps_list))
