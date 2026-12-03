def get_name():
    return input("Enter student name: ")


def get_score():
    return int(input("Enter score: "))


def determine_status(score):
    if score >= 50:
        return "Pass"
    else:
        return "Fail"


def display_results(name, score, status):
    print(f"Student: {name}")
    print(f"Score: {score}")
    print(f"Status: {status}")


name = get_name()
score = get_score()
status = determine_status(score)
display_results(name, score, status)