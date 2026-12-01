from math import isfinite


def summarize(text, threshold=7):
    try:
        grades = [float(token) for token in text.split()]
    except ValueError:
        raise ValueError("Введите оценки числами через пробел") from None
    if not grades:
        raise ValueError("Введите хотя бы одну оценку")
    if not all(isfinite(x) and 0 <= x <= 10 for x in [*grades, threshold]):
        raise ValueError("Оценки и порог должны быть числами от 0 до 10")
    average = sum(grades) / len(grades)
    return average, average < threshold


if __name__ == "__main__":
    try:
        mean, below = summarize(input("Оценки через пробел: "))
        print(f"Средний балл: {mean:.2f}. Ниже порога: {below}")
    except ValueError as error:
        print(f"Ошибка ввода: {error}")
