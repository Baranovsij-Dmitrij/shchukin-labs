from math import isfinite


def summarize(text, threshold=7):
    grades = [float(token) for token in text.split()]
    average = sum(grades) / len(grades)
    return average, average < threshold


if __name__ == "__main__":
    try:
        mean, below = summarize(input("Оценки через пробел: "))
        print(f"Средний балл: {mean:.2f}. Ниже порога: {below}")
    except ValueError as error:
        print(f"Ошибка ввода: {error}")
