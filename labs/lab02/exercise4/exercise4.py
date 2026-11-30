def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    return check_horizontal(x1, w1, x2, w2) and check_vertical(y1, h1, y2, h2)

def check_horizontal(x1, w1, x2, w2):
    if x1 + w1 > x2 or x1 < x2 + w2:
        return True
    else:
        return False

def check_vertical(y1, h1, y2, h2):
    if y1 - h1 < y2 or y1 > y2 - h2:
        return True
    else:
        return False

print(check_collision(0, 0, 10, 10, 5, 5, 10, 10))

