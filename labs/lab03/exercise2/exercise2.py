station_list = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]

def find_station(station_list, station):

    station_index = -1

    for i in range (len(station_list)):
        if station_list[i] == station:
            station_index = i

    return station_index

def count_stops(station_list, station_start, station_end):
    index_start = find_station(station_list, station_start)
    index_end = find_station(station_list, station_end)

    if index_start != -1 and index_end != -1:
        stops = index_end - index_start
        return stops
    else:
        return -1

print(count_stops(station_list, "Marina", "Sentosa"))
