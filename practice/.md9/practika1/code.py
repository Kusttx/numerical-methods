import numpy as np

A = np.array([
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3]
], dtype=float)

b = np.array([30, 25, 24, 27], dtype=float)

n = len(b)


def print_matrix(A, b):
    M = np.column_stack((A, b))
    for row in M:
        print("  ".join(f"{x:10.4f}" for x in row))
    print()


def back_substitution(A, b):
    x = np.zeros(n)

    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - np.dot(A[i, i + 1:], x[i + 1:])) / A[i, i]

    return x


def gauss(A, b, pivot=False):
    A = A.copy().astype(float)
    b = b.copy().astype(float)
    swaps = 0

    if pivot:
        print("\nМЕТОД ГАУССА С ВЫБОРОМ ГЛАВНОГО ЭЛЕМЕНТА")
    else:
        print("\nМЕТОД ГАУССА БЕЗ ВЫБОРА ГЛАВНОГО ЭЛЕМЕНТА")

    print("\nИсходная матрица:")
    print_matrix(A, b)

    for k in range(n - 1):

        if pivot:
            max_row = k + np.argmax(np.abs(A[k:, k]))

            if max_row != k:
                A[[k, max_row]] = A[[max_row, k]]
                b[[k, max_row]] = b[[max_row, k]]
                swaps += 1

                print(f"Перестановка строк {k + 1} и {max_row + 1}")
                print_matrix(A, b)

        print(f"Шаг {k + 1}")
        print(f"Ведущий элемент: {A[k, k]:.6f}")

        if abs(A[k, k]) < 1e-12:
            raise ValueError("Нулевой ведущий элемент")

        for i in range(k + 1, n):
            m = A[i, k] / A[k, k]
            A[i, k:] -= m * A[k, k:]
            b[i] -= m * b[k]

        print_matrix(A, b)

    if abs(A[n - 1, n - 1]) < 1e-12:
        raise ValueError("Нулевой ведущий элемент")

    x = back_substitution(A, b)

    print("Решение:")
    for i in range(n):
        print(f"x{i + 1} = {x[i]:.10f}")

    print(f"Количество перестановок: {swaps}")

    print("Диагональные элементы:")
    print(np.diag(A))

    return x, swaps


print("ИСХОДНАЯ РАСШИРЕННАЯ МАТРИЦА [A | b]")
print_matrix(A, b)

x1, swaps1 = gauss(A, b, pivot=False)

x2, swaps2 = gauss(A, b, pivot=True)

x_numpy = np.linalg.solve(A, b)

print("\nСРАВНЕНИЕ С NUMPY")

print("Без выбора:", x1)
print("С выбором:", x2)
print("NumPy:", x_numpy)

print("Без выбора совпадает с NumPy:", np.allclose(x1, x_numpy))
print("С выбором совпадает с NumPy:", np.allclose(x2, x_numpy))

print("\nПРОВЕРКА ПОДСТАНОВКОЙ")

for i in range(n):
    print(f"Уравнение {i + 1}: {A[i] @ x1:.10f} = {b[i]:.10f}")

print("\nПОГРЕШНОСТЬ")

print("Без выбора:", np.linalg.norm(A @ x1 - b))
print("С выбором:", np.linalg.norm(A @ x2 - b))

print("\nИТОГОВОЕ СРАВНЕНИЕ")

print("Перестановки без выбора:", swaps1)
print("Перестановки с выбором:", swaps2)

print("\nИТОГОВОЕ РЕШЕНИЕ")

for i in range(n):
    print(f"x{i + 1} = {x_numpy[i]:.6f}")