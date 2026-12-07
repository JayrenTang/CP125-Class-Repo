seat_list = [1, 0, 0, 1, 0, 1, 0, 0]

def has_adjacent_seats(seat_list):

    for i in range(len(seat_list) - 1):
        if seat_list[i] == 0 and seat_list[i + 1] == 0:
            return True

    return False

print(has_adjacent_seats(seat_list))