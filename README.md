# Лабораторная № 3 · Калькулятор оценок

**Барановский Дмитрий · Вариант 1**

## Постановка

Напишите тесты и измерьте покрытие для модуля ниже.

```python
# main.py
from typing import List


def add_grade(grades: List[float], grade: float) -> List[float]:
    if grade < 0 or grade > 10:
        raise ValueError("grade must be in [0, 10]")
    grades.append(grade)
    return grades


def average(grades: List[float]) -> float:
    if not grades:
        raise ValueError("empty grades")
    return sum(grades) / len(grades)


def max_grade(grades: List[float]) -> float:
    if not grades:
        raise ValueError("empty grades")
    return max(grades)


def min_grade(grades: List[float]) -> float:
    if not grades:
        raise ValueError("empty grades")
    return min(grades)


def count_below(grades: List[float], threshold: float) -> int:
    return sum(1 for g in grades if g < threshold)
```

В виртуальном окружении выполните `python -m pip install -r requirements.txt`, затем `python -m coverage run --source=main -m unittest -v` и `python -m coverage report -m`. Обычный прогон — `python -m unittest -v`.
