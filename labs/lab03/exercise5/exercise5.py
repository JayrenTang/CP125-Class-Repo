def find_position(checkpoint_list, car_number):

    for i in range(len(checkpoint_list)):
        if checkpoint_list[i] == car_number:
            return i

def did_overtake(checkpoint_list1, checkpoint_list2, car_number1, car_number2):

    position_car1_before = find_position(checkpoint_list1, car_number1)
    position_car1_after = find_position(checkpoint_list2, car_number1)
    position_car2_before = find_position(checkpoint_list1, car_number2)
    position_car2_after = find_position(checkpoint_list2, car_number2)

    if position_car1_before < position_car2_before and position_car1_after > position_car2_after:
        return True
    else:
        return False