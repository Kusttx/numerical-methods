import numpy as np
from decimal import Decimal, getcontext

getcontext().prec = 50

eps = 1e-12


def gauss_solve(A, b, pivot=False):
    A = A.copy().astype(float)
    b = b.copy().astype(float)
    n = len(b)

    for k in range(n):

        if pivot:
            max_row = k + np.argmax(np.abs(A[k:, k]))

            if max_row != k:
                A[[k, max_row]] = A[[max_row, k]]
                b[[k, max_row]] = b[[max_row, k]]

        if abs(A[k, k]) < eps:
            raise ValueError("Ведущий элемент слишком мал")

        for i in range(k + 1, n):
            m = A[i, k] / A[k, k]
            A[i, k:] -= m * A[k, k:]
            b[i] -= m * b[k]

    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - np.dot(A[i, i + 1:], x[i + 1:])) / A[i, i]

    return x


def exact_solution(a):
    a = Decimal(str(a))
    b1 = Decimal("2")
    b2 = Decimal("2.000001")

    x2 = (b2 - b1) / (a - Decimal("1"))
    x1 = b1 - x2

    return np.array([float(x1), float(x2)])


def run_test(a, name):
    A = np.array([
        [1.0, 1.0],
        [1.0, a]
    ])

    b = np.array([2.0, 2.000001])

    exact = exact_solution(a)

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    print("\nМатрица A:")
    print(A)

    print("\nВектор b:")
    print(b)

    print("\nРешение без pivoting:")
    x1 = gauss_solve(A, b, pivot=False)
    print(x1)

    print("\nРешение с pivoting:")
    x2 = gauss_solve(A, b, pivot=True)
    print(x2)

    print("\nРешение NumPy:")
    x_numpy = np.linalg.solve(A, b)
    print(x_numpy)

    print("\nТочное решение:")
    print(exact)

    print("\nОшибки относительно точного решения:")
    print("Без pivoting:", np.linalg.norm(x1 - exact))
    print("С pivoting:", np.linalg.norm(x2 - exact))
    print("NumPy:", np.linalg.norm(x_numpy - exact))

    print("\nЧисло обусловленности:")
    cond = np.linalg.cond(A)
    print(cond)

    print("\nПроверка подстановкой:")
    print("Без pivoting:", A @ x1)
    print("С pivoting:", A @ x2)
    print("Исходный вектор:", b)

    print("\nСовпадение результатов:")
    print("Без pivoting и NumPy:", np.allclose(x1, x_numpy))
    print("С pivoting и NumPy:", np.allclose(x2, x_numpy))

    return x1, x2, exact, cond


print("РУЧНОЕ РЕШЕНИЕ")

print("x1 + x2 = 2")
print("x1 + 1.000001*x2 = 2.000001")
print("Вычитаем первое уравнение из второго:")
print("0.000001*x2 = 0.000001")
print("x2 = 1")
print("x1 = 1")

result1 = run_test(
    1.000001,
    "ВАРИАНТ 1: 1.000001"
)

result2 = run_test(
    1.0000000001,
    "ВАРИАНТ 2: 1.0000000001"
)

print("\n" + "=" * 60)
print("ОБЩАЯ ТАБЛИЦА РЕЗУЛЬТАТОВ")
print("=" * 60)

print(
    f"{'Вариант':<20}"
    f"{'x1':<18}"
    f"{'x2':<18}"
    f"{'cond(A)':<18}"
)

for name, result in [
    ("1.000001", result1),
    ("1.0000000001", result2)
]:
    x = result[1]
    cond = result[3]

    print(
        f"{name:<20}"
        f"{x[0]:<18.10f}"
        f"{x[1]:<18.10f}"
        f"{cond:<18.6e}"
    )

print("\nПРОГРАММА ЗАВЕРШЕНА")