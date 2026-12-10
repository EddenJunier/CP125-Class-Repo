# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, car_number):
    for i in range(len(checkpoint)):
        if checkpoint[i] == car_number:
            return i
    return -1

def did_overtake(checkpoint1, checkpoint2, car1, car2):

    car1_pos1 = find_position(checkpoint1, car1)
    car2_pos1 = find_position(checkpoint1, car2)

    car1_pos2 = find_position(checkpoint2, car1)
    car2_pos2 = find_position(checkpoint2, car2)
    
    was_behind = car1_pos1 > car2_pos1
    is_ahead = car1_pos2 < car2_pos2
    
    return was_behind and is_ahead
