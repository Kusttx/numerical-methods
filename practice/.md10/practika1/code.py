
import numpy as np
import matplotlib.pyplot as plt

A_list = [
    np.array([[10, -1, 2],
              [-1, 11, -1],
              [2, -1, 10]], dtype=float),

    np.array([[5, -1, 2],
              [-1, 6, -1],
              [2, -1, 5]], dtype=float),

    np.array([[3, -1, 2],
              [-1, 4, -1],
              [2, -1, 3]], dtype=float)
]

b = np.array([6, 25, -11], dtype=float)
eps = 1e-10
max_iter = 1000


def jacobi(A, b, eps, max_iter):
    D = np.diag(A)
    R = A - np.diagflat(D)
    x = np.zeros(len(b))
    residuals = []

    for k in range(max_iter):
        x_new = (b - R @ x) / D
        residual = np.linalg.norm(A @ x_new - b)
        residuals.append(residual)

        if residual < eps:
            return x_new, residuals, "ok"

        if residual > 1e6 * residuals[-2] if len(residuals) > 1 else False:
            return x_new, residuals, "diverged"

        x = x_new

    return x, residuals, "max_iter"


print("ЗАДАНИЕ 1")
print("-" * 65)

results = []

for i, A in enumerate(A_list, 1):
    diagonal_dominance = all(
        abs(A[j, j]) > sum(abs(A[j, k]) for k in range(A.shape[1]) if k != j)
        for j in range(A.shape[0])
    )

    B = -np.linalg.inv(np.diag(np.diag(A))) @ (A - np.diagflat(np.diag(A)))
    rho = max(abs(np.linalg.eigvals(B)))

    x, residuals, status = jacobi(A, b, eps, max_iter)
    iterations = len(residuals)

    theoretical_k = np.log(eps) / np.log(rho) if rho < 1 else np.inf

    results.append((residuals, rho))

    print(f"\nСистема {i}")
    print("Строгое диагональное преобладание:", diagonal_dominance)
    print("Статус:", status)
    print("Количество итераций:", iterations)
    print("Решение:", x)
    print("Спектральный радиус:", rho)
    print("Теоретическая оценка итераций:", theoretical_k)

plt.figure(figsize=(10, 6))

for i, (residuals, rho) in enumerate(results, 1):
    plt.semilogy(residuals, label=f"Система {i}, rho={rho:.3f}")

plt.xlabel("Номер итерации")
plt.ylabel("Невязка")
plt.title("Сравнение сходимости метода Якоби")
plt.grid(True)
plt.legend()
plt.show()
