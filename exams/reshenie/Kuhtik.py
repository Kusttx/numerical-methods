
import numpy as np
import matplotlib.pyplot as plt

# Создаём матрицу и вектор
A = np.array([[1, 2],
              [3, 4]])
b = np.array([5, 11])

# Решаем систему
x = np.linalg.solve(A, b)
print("Решение:", x)

# Определитель и обратная матрица
print("Определитель:", np.linalg.det(A))
print("Обратная матрица:")
print(np.linalg.inv(A))

# Число обусловленности
print("Число обусловленности:", np.linalg.cond(A))

# Невязка
print("Невязка:", b - A @ x)

# Меняем правую часть
b2 = np.array([5.01, 11])
x2 = np.linalg.solve(A, b2)

print("\nНовое решение:", x2)

# Сравниваем решения
d = np.linalg.norm(x2 - x)
print("Разница:", d)
print("Относительное изменение:", d / np.linalg.norm(x) * 100, "%")

# Строим график y = x^2
x = np.array([-3, -2, -1, 0, 1, 2, 3])
y = x ** 2

plt.plot(x, y, marker='o')
plt.title("График функции y = x^2")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.show()
