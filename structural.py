def add_grade(grades, grade):
    grades.append(grade)


def summary(grades, threshold=4):
    if not grades:
        raise ValueError("Список оценок пуст")
    return sum(grades) / len(grades), max(grades), min(grades), sum(x < threshold for x in grades)


if __name__ == "__main__":
    grades = []
    for value in (3, 4, 8, 9):
        add_grade(grades, value)
        print(grades, summary(grades))
