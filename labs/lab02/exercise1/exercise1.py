# Lab 02 Exercise 1: Mall Parking

import math

def time_to_minutes(hour, minute):
    minutes_parked = hour * 60 + minute
    return minutes_parked

def calculate_parking_fee(minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2

    if  fee > 20:
        fee = 20
    return fee

plate1 = "WXY 1234"
plate2 = "BKT 88"
plate3 = "SAB 7701"

car1 = time_to_minutes(0, 12)
car2 = time_to_minutes(2, 30)
car3 = time_to_minutes(11, 25)

fee1 = calculate_parking_fee(car1)
fee2 = calculate_parking_fee(car2)
fee3 = calculate_parking_fee(car3)

print(f"{plate1}: {car1} min, RM{fee1:.2f}")
print(f"{plate2}: {car2} min, RM{fee2:.2f}")
print(f"{plate3}: {car3} min, RM{fee3:.2f}")