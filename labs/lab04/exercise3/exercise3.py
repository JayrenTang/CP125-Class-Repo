def get_tanks_to_refill(tank_levels, tank_capasity):
    quater = tank_capasity / 4

    tank_position = []

    for i in range(len(tank_levels)):
        if tank_levels[i] < quater:
            tank_position.append(i)

    return tank_position

print(get_tanks_to_refill([300, 40, 900, 100], 1000))


