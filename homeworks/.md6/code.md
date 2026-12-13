# Практические задания по численным методам

## Задание 1. Метод Гаусса с выбором ведущего элемента

Файл: `task1.py`

```python
import numpy as np


def print_augmented(A, b, title=""):
    if title:
        print(f"\n{title}")

    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[{row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, pivoting=True, verbose=True, eps=1e-12):
    A = [row[:] for row in A]
    b = b[:]
    n = len(A)
    swaps = 0

    if verbose:
        print_augmented(A, b, "Исходная расширенная матрица [A | b]")

    for k in range(n):
        pivot = k

        if pivoting:
            pivot = max(range(k, n), key=lambda i: abs(A[i][k]))

        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        if pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1

            if verbose:
                print(f"\nШаг {k+1}: меняем строки {k+1} и {pivot+1}")
                print_augmented(A, b)

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]

            if abs(factor) < eps:
                continue

            for j in range(k, n):
                A[i][j] -= factor * A[k][j]

            b[i] -= factor * b[k]

            if verbose:
                print(f"\nШаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}")
                print_augmented(A, b)

    x = [0.0] * n

    if verbose:
        print("\nОбратная подстановка:")

    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]

        if verbose:
            print(f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}")

    return x, swaps


A = [
    [2, 4, -2],
    [1, 3, 1],
    [3, 5, -3],
]

b = [2, 7, 1]

print("det A =", round(np.linalg.det(A), 6))
print("rank A =", np.linalg.matrix_rank(A))
print("cond A =", round(np.linalg.cond(A), 6))

print("\n========== Без выбора ведущего элемента ==========")
x_no, swaps_no = gauss_solve(A, b, pivoting=False)

print("\n========== С выбором ведущего элемента ==========")
x_piv, swaps_piv = gauss_solve(A, b, pivoting=True)

x_np = np.linalg.solve(A, b)

print("\n вариант       решение          | совпадает с NumPy | перестановок")
for name, x, s in [
    ("без pivoting", x_no, swaps_no),
    ("с pivoting", x_piv, swaps_piv)
]:
    print(
        f"{name:<13} | {np.round(x, decimals=6)} | "
        f"{str(np.allclose(x, x_np)):>17} | {s:>12}"
    )

print("numpy.solve   |", np.round(x_np, decimals=6))

print("\nПроверка подстановкой (с pivoting):")
for i in range(3):
    left = sum(A[i][j] * x_piv[j] for j in range(3))
    print(
        f"уравнение {i+1}: {left:.10f} = {b[i]}, "
        f"невязка {abs(left - b[i]):.2e}"
    )
```

### Скриншоты задания 1

![Скриншот 1 задания 1](screenshots/1(1).png)

![Скриншот 2 задания 1](screenshots/1(2).png)

![Скриншот 3 задания 1](screenshots/1(3).png)

![Скриншот 4 задания 1](screenshots/1(4).png)

---

## Задание 2. Исследование сходимости метода Якоби

Файл: `task2.py`

```python
import itertools
import numpy as np
import matplotlib.pyplot as plt


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag

        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")

        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"

        prev_residual = residual

        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


def check_dominance(A, title):
    print(title)

    for i in range(len(A)):
        diag = abs(A[i, i])
        other = np.sum(np.abs(A[i])) - diag

        print(
            f"строка {i + 1}: |a_ii| = {diag:.0f}, "
            f"сумма остальных = {other:.0f} -> "
            f"{'ДА' if diag > other else 'НЕТ'}"
        )


A = np.array([
    [1, 2, 3, 4],
    [4, -1, 2, 2],
    [2, 3, 1, -1],
    [2, 2, 3, 5]
], dtype=float)

b = np.array([5, 8, 10, 3], dtype=float)

x_np = np.linalg.solve(A, b)
print("Точное решение:", x_np, "\n")

check_dominance(A, "Доминирование до перестановки:")

B = np.eye(4) - A / np.diag(A)[:, None]
print(f"rho(B) = {max(abs(np.linalg.eigvals(B))):.4f}\n")

x1, j1, s1 = jacobi(A, b, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(
    f"Эксперимент 1: статус {s1}, итераций {len(j1)}, "
    f"последняя невязка {j1[-1]['residual']:.2e}\n"
)

p = [1, 0, 3, 2]
A2, b2 = A[p], b[p]

check_dominance(A2, "Доминирование после перестановки строк 1<->2 и 3<->4:")

B2 = np.eye(4) - A2 / np.diag(A2)[:, None]
print(f"rho(B2) = {max(abs(np.linalg.eigvals(B2))):.4f}\n")

x2, j2, s2 = jacobi(A2, b2, x0=np.zeros(4), eps=1e-10, max_iter=500)
print(f"Эксперимент 2: статус {s2}, итераций {len(j2)}\n")

print("Перебор всех перестановок строк, где rho(B) < 1:")
for p in itertools.permutations(range(4)):
    d = np.diag(A[list(p)])
    if np.any(d == 0):
        continue

    rho = max(abs(np.linalg.eigvals(np.eye(4) - A[list(p)] / d[:, None])))

    if rho < 1:
        print(f"порядок строк {[i + 1 for i in p]}: rho(B) = {rho:.4f}")


p3 = [1, 2, 0, 3]
A3, b3 = A[p3], b[p3]

check_dominance(A3, "Доминирование для порядка строк 2, 3, 1, 4:")

x3, j3, s3 = jacobi(A3, b3, x0=np.zeros(4), eps=1e-10, max_iter=500)

print(f"Эксперимент 2б: статус {s3}, итераций {len(j3)}, x = {np.round(x3, 6)}")
print(f"ошибка относительно numpy: {np.linalg.norm(x3 - x_np):.2e}\n")

print("Эксперимент 3 (порядок строк 2, 3, 1, 4):")
print("    x0       | итерации | статус")

for name, x0 in [
    ("нули", np.zeros(4)),
    ("единицы", np.ones(4)),
    ("случайный", np.random.default_rng(0).normal(size=4))
]:
    _, j, s = jacobi(A3, b3, x0=x0, eps=1e-10, max_iter=500)
    print(f"{name:9} | {len(j):8} | {s}")


fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))

ax1.semilogy([r["residual"] for r in j1], "r-")
ax1.set_title("Эксперимент 1: без перестановки")

ax2.semilogy([r["residual"] for r in j2], "b-")
ax2.set_title("Эксперимент 2: строки 1<->2, 3<->4")

ax3.semilogy([r["residual"] for r in j3], "b-o")
ax3.set_title("Эксперимент 2б: порядок 2, 3, 1, 4")

for ax in (ax1, ax2, ax3):
    ax.set_xlabel("Итерация")
    ax.set_ylabel("Невязка")
    ax.grid(True, which="both", alpha=0.3)

plt.tight_layout()
plt.show()
```

### Скриншоты задания 2

![Скриншот 1 задания 2](screenshots/2(1).png)

![Скриншот 2 задания 2](screenshots/2(2).png)

![Скриншот 3 задания 2](screenshots/2(3).png)

![Скриншот 4 задания 2](screenshots/2(4).png)

![Скриншот 5 задания 2](screenshots/2(5).png)