# Практические задания по Python

## Задание 1. Абсолютная и относительная погрешность

```python
import math

pairs = [
    ("3.14 и π", 3.14, math.pi),
    ("2.718 и e", 2.718, math.e),
    ("9.8 и 9.81", 9.8, 9.81),
    ("0.333 и 1/3", 0.333, 1 / 3),
]

results = []

for name, x, exact in pairs:
    d_abs = abs(x - exact)
    d_rel = d_abs / abs(exact) * 100
    results.append((name, d_abs, d_rel))
    print(f"{name:<12} Δx = {d_abs:.6f}   δx = {d_rel:.4f} %")

print()
print("по Δx (лучше → хуже):",
      [r[0] for r in sorted(results, key=lambda r: r[1])])

print("по δx (лучше → хуже):",
      [r[0] for r in sorted(results, key=lambda r: r[2])])
```

![Задание 1](screenshot/1(1).png)
![Задание 1](screenshot/1(2).png)

## Задание 2. Расчёт погрешности измерений

```python
items = [
    ("мост, м", 1247, 1250),
    ("болт, мм", 9.7, 10.0),
]

for name, x, exact in items:
    d_abs = abs(x - exact)
    d_rel = d_abs / abs(exact) * 100
    print(f"{name:<9} Δx = {d_abs:.1f}   δx = {d_rel:.2f} %")
```

![Задание 2](screenshot/2(1).png)
![Задание 2](screenshot/2(2).png)

## Задание 3. Функция относительной погрешности

```python
import math

def relative_error(approx, exact):
    if exact == 0:
        return float('inf')
    return abs(approx - exact) / abs(exact)


pairs = [
    (3.14, math.pi),
    (2.718, math.e),
    (9.8, 9.81),
    (0.333, 1 / 3),
]

for approx, exact in pairs:
    print(f"relative_error({approx}, {exact:.6f}) = {relative_error(approx, exact):.6f}")

print()
print(f"relative_error(1, 0) = {relative_error(1, 0)}")
```

![Задание 3](screenshot/3(1).png)
![Задание 3](screenshot/3(2).png)

## Задание 4. Повторное применение функции relative_error

```python
import math

def relative_error(approx, exact):
    if exact == 0:
        return float('inf')
    return abs(approx - exact) / abs(exact)


pairs = [
    (3.14, math.pi),
    (2.718, math.e),
    (9.8, 9.81),
    (0.333, 1 / 3),
]

for approx, exact in pairs:
    print(f"relative_error({approx}, {exact:.6f}) = {relative_error(approx, exact):.6f}")

print()
print(f"relative_error(1, 0) = {relative_error(1, 0)}")
```

![Задание 4](screenshot/4(2).png)
![Задание 4](screenshot/4(1).png)

## Задание 5. Оценка границ погрешности

```python
x = 47.3
delta = 0.001

a = x / (1 + delta)
b = x / (1 - delta)
print(f"точно:      [{a:.6f}, {b:.6f}]")

d = abs(x) * delta
print(f"Δx ≈ |x|·δx = {d:.4f}")
print(f"приближённо: [{x - d:.4f}, {x + d:.4f}]")
print(f"ответ:       [{x - d:.2f}, {x + d:.2f}]")
```

![Задание 5](screenshot/5(1).png)
![Задание 5](screenshot/5(2).png)

## Задание 6. Сравнение точности двух датчиков

```python
delta_a = 0.3
delta_b = 0.005

t_max = delta_a / delta_b
print(f"датчик B не хуже A при |T| <= {t_max:.0f} °C")
print()

for t in [-30, 0, 20, 60, 100, 300]:
    err_b = abs(t) * delta_b
    better = "B" if err_b < delta_a else ("одинаково" if err_b == delta_a else "A")
    print(f"T = {t:>4} °C   ошибка A = {delta_a:.2f}   ошибка B = {err_b:.2f}   точнее: {better}")
```

## Задание 7. Определение количества значащих цифр

```python
def significant(s):
    digits = s.replace(".", "").lstrip("0")
    if "." in s:
        return len(digits), len(digits)
    return len(digits.rstrip("0")), len(digits)


numbers = ["0.004520", "1200", "1.200", "10.03", "0.03050", "250000"]

for s in numbers:
    lo, hi = significant(s)
    if lo == hi:
        print(f"{s:>9}: {lo} знач. цифр  →  {float(s):.{lo - 1}e}")
    else:
        print(f"{s:>9}: от {lo} до {hi} знач. цифр (неоднозначно)  →  "
              f"{float(s):.{lo - 1}e} ... {float(s):.{hi - 1}e}")
```

![Задание 7](screenshot/7(1).png)
![Задание 7](screenshot/7(2).png)

## Задание 8. Округление и значащие цифры

```python
x = 4.738291
delta = 0.02

x_round = round(x, 2)
print(f"неверно: {x} ± {delta}")
print(f"верно:    {x_round} ± {delta}")
print(f"значащих цифр осталось: {len(str(x_round).replace('.', ''))}")
```

![Задание 8](screenshot/8(1).png)
![Задание 8](screenshot/8(2).png)

## Задание 9. Сравнение способов округления

```python
import math
import numpy as np

print(round(0.5), round(1.5), round(2.5), round(3.5),
      round(-0.5), round(-1.5), round(-2.5))

rng = np.random.default_rng(42)
vals = [k + 0.5 for k in rng.integers(low=0, high=10, size=1000000)]

exact = math.fsum(vals)
up = math.fsum(math.floor(v + 0.5) for v in vals)
banker = math.fsum(round(v) for v in vals)

print()
print(f"точная сумма:       {exact:.1f}")
print(f"0.5 вверх:          {up:.1f}   сдвиг = {up - exact:+.1f}")
print(f"banker's rounding:  {banker:.1f}   сдвиг = {banker - exact:+.1f}")
```
![Задание 9](screenshot/9(1).png)
![Задание 9](screenshot/9(2).png)

## Задание 10. Накопление ошибки при суммировании

```python
import math

terms = [1 / k for k in range(1, 101)]

s_a = 0.0
for t in terms:
    s_a += t

s_b = 0.0
for t in terms:
    s_b += round(t, 3)

exact = math.fsum(terms)

d_a = abs(s_a - exact)
d_b = abs(s_b - exact)

print(f"эталон fsum:       S = {exact:.15f}")
print(f"(а) без округлений: S = {s_a:.15f}   ΔS = {d_a:.2e}   δS = {d_a / exact:.2e}")
print(f"(б) округление до 3: S = {s_b:.15f}   ΔS = {d_b:.2e}   δS = {d_b / exact:.2e}")

if d_a == 0:
    print("ошибка (а) равна 0, поэтому (б) хуже «бесконечно»")
else:
    print(f"ошибка (б) больше в {d_b / d_a:.0f} раз")
```

![Задание 10](screenshot/10(1).png)
![Задание 10](screenshot/10(2).png)

## Задание 11. Особенности представления чисел с плавающей точкой

```python
import math

s = 0.1 + 0.2
print(f"0.1 + 0.2 = {s}")
print(f"0.1 + 0.2 == 0.3:       {s == 0.3}")
print(f"math.isclose(0.1 + 0.2, 0.3): {math.isclose(s, 0.3)}")

d_abs = abs(s - 0.3)
print()
print(f"Δ = {d_abs:.3e}")
print(f"δ = {d_abs / 0.3:.3e}")
```

![Задание 11](screenshot/11(1).png)
![Задание 11](screenshot/11(2).png)

## Задание 12. Сравнение способов суммирования

```python
import math
import sys

arr = [0.1] * 1000000
exact = 1e5

total = 0.0
for x in arr:
    total += x

results = [
    ("цикл for", total),
    ("sum(arr)", sum(arr)),
    ("math.fsum(arr)", math.fsum(arr)),
]

print(f"Python {sys.version.split()[0]}")
print()
print("    способ       |      результат       |    Δ    |    δ")
print("-" * 65)

for name, s in results:
    d = abs(s - exact)
    print(f"{name:<15} | {s:.12f} | {d:.3e} | {d / exact:.3e}")
```

![Задание 12](screenshot/12(1).png)
![Задание 12](screenshot/12(2).png)

## Задание 13. Влияние порядка суммирования

```python
import math

small = [1e-10] * 500000
big = [1e6] * 500000

s_a = 0.0
for x in small + big:
    s_a += x

s_b = 0.0
for x in big + small:
    s_b += x

exact = math.fsum(small + big)

print(f"fsum:                    {exact:.10f}")
print(f"(а) маленькие → большие: {s_a:.10f}   Δ = {abs(s_a - exact):.2e}")
print(f"(б) большие → маленькие: {s_b:.10f}   Δ = {abs(s_b - exact):.2e}")
print()
print(f"сумма маленьких отдельно: {math.fsum(small):.10f}")
```

![Задание 13](screenshot/13(1).png)
![Задание 13](screenshot/13(2).png)

## Задание 14. Накопление ошибки при многократном умножении

```python
import math

x = 1.0
first = {1e-9: None, 1e-6: None, 1e-3: None}

print(" шаг  |      x       |    δx")
print("-" * 40)

for n in range(1, 10001):
    x *= 1.0001
    exact = math.exp(n * math.log(1.0001))
    d = abs(x - exact)

    for level in first:
        if first[level] is None and d > level:
            first[level] = n

    if n % 1000 == 0:
        print(f"{n:5} | {x:.14f} | {d:.2e}")

print()
for level, n in first.items():
    print(f"δx > {level:.0e}: {n} шагов" if n else
          f"δx > {level:.0e}: не превысила за 10000 шагов")
```

![Задание 14](screenshot/14(1).png)
![Задание 14](screenshot/14(2).png)

## Задание 15. Сравнение float, Decimal и целочисленного накопления

```python
from decimal import Decimal, getcontext

getcontext().prec = 28
n = 1000000

# (а) float
acc_float = 0.0
for _ in range(n):
    acc_float += 0.01

# (б) Decimal
acc_dec = Decimal("0")
for _ in range(n):
    acc_dec += Decimal("0.01")

# целые копейки
acc_kop = 0
for _ in range(n):
    acc_kop += 1

exact = Decimal("10000.00")
diff_float = abs(Decimal(acc_float) - exact)

print(f"float:   {acc_float:.10f} руб.")
print(f"Decimal: {acc_dec} руб.")
print(f"копейки: {acc_kop // 100}.{acc_kop % 100:02d} руб. ({acc_kop} коп.)")
print()
print(f"расхождение float:   {diff_float:.10f} руб.   = {diff_float / exact * 100:.2e} %")
print(f"расхождение Decimal: {abs(acc_dec - exact)} руб.")
print(f"расхождение копеек: {abs(acc_kop - 1000000)} коп.")
```

![Задание 15](screenshot/15(1).png)
![Задание 15](screenshot/15(2).png)