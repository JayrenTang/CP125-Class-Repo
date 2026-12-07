def count_bright_spots(pixel_list):

    bright_spots = 0

    for i in range(len(pixel_list) - 2):
        if pixel_list[i+1] > pixel_list[i] and pixel_list[i+1] > pixel_list[i+2]:
            bright_spots += 1

    return bright_spots
