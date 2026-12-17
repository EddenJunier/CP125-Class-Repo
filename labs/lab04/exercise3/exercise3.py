# Lab 04 Exercise 3: Tanks to Refill

def get_tanks_to_refill(tank_levels, capacity):
    below_quarter = capacity / 4

    position = []

    for item in tank_levels:
        if item < below_quarter:
            position.append(tank_levels.index(item))

    return position