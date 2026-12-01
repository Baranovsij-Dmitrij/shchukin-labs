# Учебные суммы в условных денежных единицах.
RULES = ((9, 200), (7, 100), (0, 0))


def scholarship(average):
    if not 0 <= average <= 10:
        raise ValueError("Средний балл вне шкалы 0–10")
    return next(amount for threshold, amount in RULES if average >= threshold)


if __name__ == "__main__":
    print("<!doctype html><meta charset=utf-8><title>Стипендия</title><h1>Стипендия по среднему баллу</h1>")
    print("<p>Применяется первая подходящая строка сверху.</p><table><tr><th>Балл от</th><th>Сумма</th></tr>")
    for threshold, amount in RULES:
        print(f"<tr><td>{threshold}</td><td>{amount}</td></tr>")
    print("</table>")
