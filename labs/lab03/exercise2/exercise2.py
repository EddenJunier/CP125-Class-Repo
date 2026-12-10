def find_station(stations, station_name):
    for i in range(len(stations)):
        if stations[i] == station_name:
            return i
    return -1

def count_stops(stations, start_station, end_station):

    start_index = find_station(stations, start_station)
    end_index = find_station(stations, end_station)
    
    if start_index == -1 or end_index == -1:
        return -1
    
    if end_index > start_index:
        return end_index - start_index
    else:
        return start_index - end_index