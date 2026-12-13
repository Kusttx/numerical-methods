# Практические задания по численным методам

## Задание 1. Метод бисекции для функции f(x) = x³ - 2x - 5

Файл: `main.py`

```python
import math
from bisection import bisection, print_journal


def f(x):
    return x**3 - 2 * x - 5


a, b, eps = 2, 3, 1e-6

print(f"f(2) = {f(a)}, f(3) = {f(b)} -> смена знака есть")

root, journal, status = bisection(f, a, b, eps=eps)
print_journal(journal, title="f(x) = x^3 - 2x - 5, [2, 3]")

first = next(
    row["iter"] for row in journal
    if row["length"] < eps
)

print(f"\nкорень = {root:.6f}, статус: {status}")
print(f"|f(корень)| = {abs(f(root)):.2e} < 1e-6: {abs(f(root)) < 1e-6}")
print(f"длина интервала впервые < 1e-6 на итерации {first}")
print(
    f"теория: log2(Δ0 / ε) = log2(1 / 1e-6) = "
    f"{math.log2((b - a) / eps):.2f}"
)
```

### Скриншоты задания 1

![Скриншот 1](screenshots/1(1).png)

![Скриншот 2](screenshots/1(2).png)

---

## Задание 2. Локализация корней функции f(x) = x³ - 4x

Файл: `task2.py`

```python
import numpy as np
import matplotlib.pyplot as plt
from bisection import bisection


def f(x):
    return x**3 - 4 * x


print("Значения f с шагом 0.5:")
for x in np.arange(-3, 3.01, 0.5):
    print(f"f({x:>4.1f}) = {f(x):>7.3f}")

intervals = [(-3, -1.5), (-0.5, 0.5), (1.5, 3)]
exact = [-2, 0, 2]

print(f"\n{'интервал':>12} | {'корень (числ.)':>15} | {'аналит.':>7} | {'|Δ|':>9} | итераций")

for (a, b), x_exact in zip(intervals, exact):
    root, journal, status = bisection(f, a, b, eps=1e-8)
    print(
        f"[{a:>4}, {b:>4}] | {root:>15.10f} | "
        f"{x_exact:>7} | {abs(root - x_exact):>9.2e} | "
        f"{len(journal)} ({status})"
    )

root, journal, status = bisection(f, -3, 3, eps=1e-8)
print(
    f"\nБисекция на [-3, 3] целиком: "
    f"корень {root}, итераций {len(journal)}, статус {status}"
)

x = np.linspace(-3, 3, 300)

plt.plot(x, f(x), 'b-', label='f(x) = x³ - 4x')
plt.plot(exact, [0, 0, 0], 'ro', label='корни')
plt.axhline(0, color='gray', lw=0.5)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Локализация корней')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.show()
```

### Скриншоты задания 2

![Скриншот 1](screenshots/2(1).png)

![Скриншот 2](screenshots/2(2).png)

![Скриншот 3](screenshots/2(3).png)

---

## Задание 3. Зависимость числа итераций бисекции от точности

Файл: `task3.py`

```python
import math
import matplotlib.pyplot as plt
from bisection import bisection


def f(x):
    return math.exp(x) - 3 * x


a, b = 0, 1
print(f"f(0) = {f(a):.4f}, f(1) = {f(b):.4f} -> смена знака есть\n")

eps_list = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
iters = []

print(f"{'eps':>7} | {'итераций':>8} | {'теория log2(1/eps)':>18} | {'длина финального интервала':>26} | {'|f(корень)|':>12}")

for eps in eps_list:
    root, journal, status = bisection(f, a, b, eps=eps)
    n = len(journal)
    iters.append(n)

    print(
        f"{eps:7.0e} | {n:8} | "
        f"{math.log2((b - a) / eps):18.2f} | "
        f"{journal[-1]['length']:26.2e} | "
        f"{abs(f(root)):12.2e}"
    )

plt.semilogx(eps_list, iters, 'bo-')
plt.gca().invert_xaxis()
plt.grid(True, which="both", alpha=0.3)
plt.xlabel("ε (лог-шкала)")
plt.ylabel("число итераций")
plt.title("Число итераций бисекции от точности")
plt.show()
```

### Скриншоты задания 3

![Скриншот 1](screenshots/3(1).png)

![Скриншот 2](screenshots/3(2).png)

![Скриншот 3](screenshots/3(3).png)