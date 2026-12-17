# Lab 04 Exercise 1: Above the Class Average


def count_above_average(marks):
    above = []
    if len(marks) > 0:
        average = sum(marks) / len(marks)
    for item in marks:
        if item > average :
            above.append(item)

    return len(above)

