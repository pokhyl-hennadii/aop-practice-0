def count_passed(scores):
    passed = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed += 1
    return passed


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def __str__(self):
        return f"{self.name}: {self.score}"


def task1():
    n = 479
    units = n % 10
    tens = n // 10 % 10
    hundreds = n // 100
    total = hundreds + tens + units
    is_valid = total % 2 == 0 and total > 10
    print(f"Завдання 1: n = {n} => сума = {total}, is_valid = {is_valid}")


def task2():
    assert count_passed([60, 59, 100]) == 2
    assert count_passed([-1, 101, 50]) == 0
    scores = [95, 55, 105, 74, -5, 60]
    print(f"Завдання 2: count_passed({scores}) => {count_passed(scores)}")


def task3():
    student = Student("Олена", 85)
    print(f"Завдання 3: {student} | {student.is_passed()}")


if __name__ == '__main__':
    task1()
    task2()
    task3()