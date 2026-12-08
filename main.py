def task1():
    n = 479
    digit_sum = n // 100 + n // 10 % 10 + n % 10
    is_valid = digit_sum % 2 == 0 and digit_sum > 10
    print(f"Завдання 1: n = {n} => сума = {digit_sum}, is_valid = {is_valid}")


def count_passed(scores):
    passed = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed += 1
    return passed


def task2():
    assert count_passed([95, 55, 105, 74, -5, 60]) == 3
    assert count_passed([101, -1, 59]) == 0
    scores = [95, 55, 105, 74, -5, 60]
    print(f"Завдання 2: count_passed({scores}) => {count_passed(scores)}")


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def is_passed(self):
        return self.score >= 60

    def __str__(self):
        return f"{self.name}: {self.score}"


def task3():
    student = Student("Олена", 85)
    print(f"Завдання 3: {student} | {student.is_passed()}")


if __name__ == "__main__":
    task1()
    task2()
    task3()