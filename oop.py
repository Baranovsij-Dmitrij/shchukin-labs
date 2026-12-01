class GradeBook:
    def __init__(self):
        self._grades = []

    def add(self, grade):
        self._grades.append(grade)

    def summary(self, threshold=4):
        if not self._grades:
            raise ValueError("Список оценок пуст")
        grades = self._grades
        return sum(grades) / len(grades), max(grades), min(grades), sum(x < threshold for x in grades)


if __name__ == "__main__":
    book = GradeBook()
    for value in (3, 4, 8, 9):
        book.add(value)
        print(book.summary())
