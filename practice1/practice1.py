def analyze_digits(n: int) -> tuple[int, bool]:
    hundreds = n // 100
    tens = (n // 10) % 10
    ones = n % 10
    digits_sum = hundreds + tens + ones
    is_valid = (digits_sum % 2 == 0) and (digits_sum > 10)
    return digits_sum, is_valid


def count_passed(scores: list[int]) -> int:
    passed = 0
    for score in scores:
        if score < 0 or score > 100:
            continue
        if score >= 60:
            passed += 1
    return passed


class Student:
    def __init__(self, name: str, score: int):
        self.name = name
        self.score = score

    def is_passed(self) -> bool:
        return self.score >= 60

    def __str__(self) -> str:
        return f"{self.name}: {self.score}"


assert count_passed([95, 55, 105, 74, -5, 60]) == 3
assert count_passed([-10, 0, 59, 101]) == 0

if __name__ == "__main__":
    n = 479
    digits_sum, is_valid = analyze_digits(n)
    print(f"n = {n} => сума = {digits_sum}, is_valid = {is_valid}")

    test_scores = [95, 55, 105, 74, -5, 60]
    print(count_passed(test_scores))

    student = Student("Олена", 85)
    print(f"{student} | {student.is_passed()}")
