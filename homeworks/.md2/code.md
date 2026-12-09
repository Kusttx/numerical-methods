# Задания

## Задание 1

```python
import math

# cond = |x · f'(x) / f(x)|
tasks = [
    ("√x,     x = 1e-8",       1e-8,       math.sqrt,
     lambda x: 1 / (2 * math.sqrt(x))),

    ("ln x,   x = 1.001",      1.001,      math.log,
     lambda x: 1 / x),

    ("x - 1,  x = 1.000001",   1.000001,   lambda x: x - 1,
     lambda x: 1.0),

    ("sin x,  x = π/2",        math.pi / 2, math.sin,
     math.cos),
]

results = []

for name, x, f, df in tasks:
    cond = abs(x * df(x) / f(x))
    verdict = "хорошо" if cond < 10 else "плохо"
    results.append((name, cond))
    print(f"{name:<22} cond = {cond:.3e}   обусловлена {verdict}")

print()
print("по возрастанию cond:")
for name, cond in sorted(results, key=lambda r: r[1]):
    print(f"  {name:<22} {cond:.3e}")
```

![Скриншот 1](screenshots/1(1).png)
![Скриншот 2](screenshots/1(2).png)

## Задание 2

```python
a = 1 + 1e-8
b = 1.0
f = a - b

cond_a = abs(a / f)
cond_b = abs(b / f)
print(f"cond по a = {cond_a:.3e}")
print(f"cond по b = {cond_b:.3e}")

da = 1e-9
a2 = a * (1 + da)
f2 = a2 - b
df = abs(f2 - f) / abs(f)

print()
print(f"f = {f:.6e},  f после возмущения = {f2:.6e}")
print(f"δf = {df:.3e}")
print(f"δf / δa = {df / da:.3e}   (предсказание cond = {cond_a:.3e})")
```

![Скриншот 1](screenshots/2(1).png)
![Скриншот 2](screenshots/2(2).png)

## Задание 3

```python
import math

print("    ε    |   корень x1   | сдвиг корня | сдвиг / ε")
print("-" * 55)

for eps in [1e-2, 1e-4, 1e-6]:
    a, b, c = 1.0, -2.0, 1 + eps
    d = math.sqrt(b * b - 4 * a * c)
    x1 = (-b + d) / (2 * a)
    shift = abs(x1 - 1)
    print(f"{eps:.0e}  | {x1:.14f} | {shift:.3e} | {shift / eps:.0f}")
```

![Скриншот 1](screenshots/3(1).png)
![Скриншот 2](screenshots/3(2).png)

## Задание 4

```python
import math
import mpmath

mpmath.mp.dps = 50


def r_bad(x, y):
    return math.sqrt(x * x + y * y)


def r_good(x, y):
    m = max(abs(x), abs(y))
    if m == 0:
        return 0.0
    return m * math.sqrt((x / m)**2 + (y / m)**2)


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


print("    x    |   плохо   |   хорошо   | ошибка плохого | ошибка хорошего")
print("-" * 75)

for x in [1e-200, 1e-160, 1e-100, 1.0, 1e100, 1e160, 1e200]:
    exact = mpmath.sqrt(mpmath.mpf(x)**2 + mpmath.mpf(x)**2)
    b = r_bad(x, x)
    g = r_good(x, x)
    print(f"{x:.0e} | {b:.3e} | {g:.3e} | {rel_err(b, exact):.2e} | {rel_err(g, exact):.2e}")
```

![Скриншот 1](screenshots/4(1).png)
![Скриншот 2](screenshots/4(2).png)

## Задание 5

```python
import math
import mpmath

mpmath.mp.dps = 50


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


a, c = 1.0, 1.0
print("    b    | ошибка плохого | ошибка хорошего")
print("-" * 50)

for b in [1e4, 1e8, 1e12]:
    d = math.sqrt(b * b - 4 * a * c)
    x_bad = (-b + d) / (2 * a)
    x_good = 2 * c / (-b - d)

    B = mpmath.mpf(b)
    exact = 2 * c / (-B - mpmath.sqrt(B * B - 4 * a * c))

    print(f"{b:.0e} | {rel_err(x_bad, exact):.3e} | {rel_err(x_good, exact):.3e}")
```

![Скриншот 1](screenshots/5(1).png)
![Скриншот 2](screenshots/5(2).png)

## Задание 6

```python
import math
import mpmath

mpmath.mp.dps = 50


def f_bad(x):
    return (1 - math.cos(x)) / x**2


def f_good(x):
    return 2 * math.sin(x / 2)**2 / x**2


def f_exact(x):
    x = mpmath.mpf(x)
    return (1 - mpmath.cos(x)) / x**2


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


print("    x    | lg x | ошибка плохого | lg ошибки | ошибка хорошего | lg ошибки")
print("-" * 75)

for x in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
    ex = f_exact(x)
    eb = rel_err(f_bad(x), ex)
    eg = rel_err(f_good(x), ex)

    lb = f"{math.log10(eb):.1f}" if eb > 0 else "-inf"
    lg = f"{math.log10(eg):.1f}" if eg > 0 else "-inf"

    flag = "> 1%" if eb > 0.01 else ""
    print(f"{x:.0e} | {math.log10(x):.1f} | {eb:.3e} | {lb:>6} | {eg:.3e} | {lg:>6}{flag}")
```

![Скриншот 1](screenshots/6(1).png)
![Скриншот 2](screenshots/6(2).png)

## Задание 7

```python
import math
import mpmath
import numpy as np

mpmath.mp.dps = 50


def f_bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)


def f_good(x):
    return 1 / (math.sqrt(x + 1) + math.sqrt(x))


def f_exact(x):
    x = mpmath.mpf(x)
    return mpmath.sqrt(x + 1) - mpmath.sqrt(x)


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


xs = [1e4, 1e8, 1e12, 1e14, 1e16]
errs = []

print("    x    | ошибка плохого | ошибка хорошего")
print("-" * 50)

for x in xs:
    ex = f_exact(x)
    eb = rel_err(f_bad(x), ex)
    eg = rel_err(f_good(x), ex)

    errs.append(eb)
    print(f"{x:.0e} | {eb:.3e} | {eg:.3e}")

pts = [(math.log10(x), math.log10(e)) for x, e in zip(xs, errs) if 0 < e < 1]
slope = np.polyfit([p[0] for p in pts], [p[1] for p in pts], deg=1)[0]

print()
print(f"ошибка плохого ~ x^{slope:.2f}")
```

![Скриншот 1](screenshots/7(1).png)
![Скриншот 2](screenshots/7(2).png)

## Задание 8

```python
import math
import mpmath

mpmath.mp.dps = 50


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


print("    x    | math.log(1 + x) | math.log1p(x) | ошибка log | ошибка log1p")
print("-" * 85)

for x in [1e-2, 1e-8, 1e-12, 1e-16]:
    exact = mpmath.log(1 + mpmath.mpf(x))
    bad = math.log(1 + x)
    good = math.log1p(x)

    print(f"{x:.0e} | {bad:.10e} | {good:.10e} | {rel_err(bad, exact):.2e} | {rel_err(good, exact):.2e}")

print()
print(math.log1p(-0.999))
```

![Скриншот 1](screenshots/8(1).png)
![Скриншот 2](screenshots/8(2).png)

## Задание 9

```python
import math
import mpmath

mpmath.mp.dps = 50


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


def lg(e):
    return f"{math.log10(e):.1f}" if e > 0 else "-inf"


print("    n    | lg n | цикл | lg | sum | lg | fsum | lg")
print("-" * 75)

for n in [10**5, 10**6, 10**7]:
    arr = [1 / k for k in range(1, n + 1)]
    exact = mpmath.harmonic(n)  # эталон H_n с 50 знаками

    total = 0.0
    for x in arr:
        total += x

    e1 = rel_err(total, exact)
    e2 = rel_err(sum(arr), exact)
    e3 = rel_err(math.fsum(arr), exact)

    print(f"{n:8} | {math.log10(n):.1f} | {e1:.2e} | {lg(e1)} | {e2:.2e} | {lg(e2)} | {e3:.2e} | {lg(e3)}")
```

![Скриншот 1](screenshots/9(1).png)
![Скриншот 2](screenshots/9(2).png)

## Задание 10

```python
import math
import mpmath
import numpy as np

mpmath.mp.dps = 50


def f_bad(x):
    return (1 - math.cos(x)) / x**2


def f_bad32(x):
    x = np.float32(x)
    return (np.float32(1) - np.cos(x)) / (x * x)


def f_good(x):
    return 2 * math.sin(x / 2)**2 / x**2


def f_exact(x):
    x = mpmath.mpf(x)
    return (1 - mpmath.cos(x)) / x**2


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(float(approx)) - exact) / exact))


print("(a) меняем x, алгоритм плохой, float64")
for x in [1e-2, 1e-4, 1e-6, 1e-8]:
    print(f"    x = {x:.0e}   ошибка = {rel_err(f_bad(x), f_exact(x)):.2e}")

x = 1e-2
print()
print(f"(б) x = {x:.0e}, алгоритм плохой")
print(f"    float64  ошибка = {rel_err(f_bad(x), f_exact(x)):.2e}")
print(f"    float32  ошибка = {rel_err(f_bad32(x), f_exact(x)):.2e}")

x = 1e-6
print()
print(f"(в) x = {x:.0e}, float64")
print(f"    плохой   ошибка = {rel_err(f_bad(x), f_exact(x)):.2e}")
print(f"    хороший  ошибка = {rel_err(f_good(x), f_exact(x)):.2e}")
```

![Скриншот 1](screenshots/10(1).png)
![Скриншот 2](screenshots/10(2).png)

## Задание 11

```python
import math
import mpmath

mpmath.mp.dps = 50


def f_bad(x):
    return math.log(1 + x)


def f_good(x):
    return math.log1p(x)


def rel_err(approx, exact):
    return float(abs((mpmath.mpf(approx) - exact) / exact))


print("    x    | плохой | хороший | эталон | ош. плохого | ош. хорошего")
print("-" * 85)

for k in range(1, 17):
    x = 10.0**(-k)

    ex = mpmath.log(1 + mpmath.mpf(x))
    b = f_bad(x)
    g = f_good(x)

    print(f"{x:.0e} | {b:.6e} | {g:.6e} | {mpmath.nstr(ex, 7):>13} | {rel_err(b, ex):.2e} | {rel_err(g, ex):.2e}")
```

![Скриншот 1](screenshots/11(1).png)
![Скриншот 2](screenshots/11(2).png)

## Задание 12

```python
import math
import mpmath

mpmath.mp.dps = 50

a, b, c = 1.0, 1e8, 1.0
d = math.sqrt(b * b - 4 * a * c)

x1 = (-b + d) / (2 * a)
x2 = (-b - d) / (2 * a)

B = mpmath.mpf(b)
exact = 2 * c / (-B - mpmath.sqrt(B * B - 4 * a * c))

print(f"алгоритм 1: {x1}")
print(f"алгоритм 2: {x2}")
print(f"x1 == x2: {x1 == x2}")
print()
print(f"эталон:    {mpmath.nstr(exact, 20)}")
print(f"ошибка 1:  {float(abs((x1 - exact) / exact)):.2%}")
print(f"ошибка 2:  {float(abs((x2 - exact) / exact)):.2%}")
```

![Скриншот 1](screenshots/12(1).png)
![Скриншот 2](screenshots/12(2).png)

## Задание 13

```python
import math
import mpmath
import numpy as np

mpmath.mp.dps = 50
eps = 2.2e-16


def f_bad(x):
    return math.sqrt(x + 1) - math.sqrt(x)


def f_exact(x):
    x = mpmath.mpf(x)
    return mpmath.sqrt(x + 1) - mpmath.sqrt(x)


xs = [10.0**k for k in range(2, 17)]
errs = []

print("    x    | lg x | ошибка плохого | lg ошибки | ε·x")
print("-" * 60)

for x in xs:
    e = float(abs((mpmath.mpf(f_bad(x)) - f_exact(x)) / f_exact(x)))
    errs.append(e)

    le = f"{math.log10(e):.1f}" if e > 0 else "-inf"
    print(f"{x:.0e} | {math.log10(x):4.1f} | {e:.3e} | {le:>6} | {eps * x:.1e}")

# наклон по точкам, где ошибка ещё не насытилась (< 1)
pts = [(math.log10(x), math.log10(e)) for x, e in zip(xs, errs) if 0 < e < 1]
slope = np.polyfit([p[0] for p in pts], [p[1] for p in pts], deg=1)[0]

print()
print(f"наклон lg(ошибки) от lg(x): {slope:.2f}   (предсказание ε·x даёт наклон 1)")
```

![Скриншот 1](screenshots/13(1).png)
![Скриншот 2](screenshots/13(2).png)

## Задание 14

```python
import math
import random
import sys
import numpy as np


def experiment(seed):
    random.seed(seed)
    a = [random.random() for _ in range(100000)]
    b = np.random.default_rng(seed).random(100000)
    ref_a = math.fsum(a)
    ref_b = math.fsum(b)

    return {
        "random: sum - fsum": sum(a) - ref_a,
        "random: np.sum - fsum": float(np.sum(a)) - ref_a,
        "numpy: sum - fsum": sum(b) - ref_b,
        "numpy: np.sum - fsum": float(np.sum(b)) - ref_b,
    }, (ref_a, ref_b)


print(f"Python {sys.version.split()[0]}, numpy {np.__version__}")
print()

r1, s1 = experiment(42)
r2, s2 = experiment(42)
print(f"seed 42, запуск 1: fsum = {s1}")
print(f"seed 42, запуск 2: fsum = {s2}")
print(f"запуски совпадают: {r1 == r2 and s1 == s2}")
print()

print("      разница с fsum     | seed 42 | seed 43 | seed 44")
print("-" * 65)

r3, _ = experiment(43)
r4, _ = experiment(44)

for key in r1:
    print(f"{key:27} | {r1[key]:+.2e} | {r3[key]:+.2e} | {r4[key]:+.2e}")
```

![Скриншот 1](screenshots/14(1).png)
![Скриншот 2](screenshots/14(2).png)

## Задание 15

```python
import math


def naive(arr):
    s = 0.0
    for x in arr:
        s += x
    return s


def run(fn, arr):
    try:
        return repr(fn(arr))
    except Exception as e:
        return f"{type(e).__name__}"


cases = [
    ("большие 1e300 + 1e300", [1e300, 1e300]),
    ("переполнение 1e308*2", [1e308, 1e308]),
    ("маленькие 1e-300 + 1e-300", [1e-300, 1e-300]),
    ("ноль", [0.0, 0.0]),
    ("денормализованные 1e-320", [1e-320, 1e-320]),
    ("1 + inf", [1.0, float('inf')]),
    ("inf + (-inf)", [float('inf'), float('-inf')]),
    ("1 + nan + 2", [1.0, float('nan'), 2.0]),
    ("всё вместе", [1e300, 1e-300, 0.0, 1e-320, float('inf'), float('nan')]),
]

print("          массив                 |    наивная сумма    |    fsum")
print("-" * 85)

for name, arr in cases:
    print(f"{name:29} | {run(naive, arr):20} | {run(math.fsum, arr)}")
```

![Скриншот 1](screenshots/15(1).png)
![Скриншот 2](screenshots/15(2).png)