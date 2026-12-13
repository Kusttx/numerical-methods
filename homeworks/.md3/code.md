# Задания по NumPy

## Задание 1. Свойства массива

```python
import numpy as np

a = np.arange(60).reshape(3, 4, 5)

print("shape:", a.shape)
print("ndim:", a.ndim)
print("size:", a.size)
print("dtype:", a.dtype)
print("strides:", a.strides)
print("C_CONTIGUOUS:", a.flags["C_CONTIGUOUS"])
```

![Скриншот 1](screenshots/1(1).png)
![Скриншот 2](screenshots/1(2).png)

## Задание 2. Типы данных и арифметические операции

```python
import numpy as np

a = np.array([1, 2, 3, 4])

print("a / 2 =", a / 2)
print("a // 2 =", a // 2)
print("a / 2.0 =", a / 2.0)
print("a.dtype =", a.dtype)
print("(a / 2).dtype =", (a / 2).dtype)
print("(a // 2).dtype =", (a // 2).dtype)
print("a после операций:", a)

b = np.array([1, 2, 3], dtype=np.int8)
c = b + 127

print()
print("b + 127 =", c)
print("dtype:", c.dtype)
```

![Скриншот 1](screenshots/2(1).png)
![Скриншот 2](screenshots/2(2).png)

## Задание 3. Точность float32 и float64

```python
import numpy as np
from decimal import Decimal

err32 = float(np.float32(0.1)) - 0.1
err64 = float(np.float64(0.1)) - 0.1

print("float32:", repr(err32), f"{err32:.20e}")
print("float64:", repr(err64), f"{err64:.20e}")

true32 = Decimal(float(np.float32(0.1))) - Decimal("0.1")
true64 = Decimal(float(np.float64(0.1))) - Decimal("0.1")

print()
print("ошибка float32 относительно точного 0.1:", f"{float(true32):.20e}")
print("ошибка float64 относительно точного 0.1:", f"{float(true64):.20e}")
print("ошибка float32 больше в", f"{float(true32 / true64):.3e}", "раз")
```

![Скриншот 1](screenshots/3(1).png)
![Скриншот 2](screenshots/3(2).png)

## Задание 4. Размер массивов в памяти

```python
import numpy as np

arrays = [
    ("zeros float64", np.zeros((2, 3), dtype=np.float64)),
    ("zeros float32", np.zeros((2, 3), dtype=np.float32)),
    ("ones int16", np.ones((2, 3), dtype=np.int16)),
    ("full 7 uint8", np.full((2, 3), 7, dtype=np.uint8)),
]

for name, arr in arrays:
    print(f"{name:14s} dtype={arr.dtype} nbytes={arr.nbytes}")

big64 = np.zeros((1000, 1000), dtype=np.float64)
big32 = np.zeros((1000, 1000), dtype=np.float32)

print()
print("(1000, 1000) float64:", big64.nbytes, "байт")
print("(1000, 1000) float32:", big32.nbytes, "байт")
print("экономия:", big64.nbytes - big32.nbytes, "байт")
```

![Скриншот 1](screenshots/4(1).png)
![Скриншот 2](screenshots/4(2).png)

## Задание 5. Изменение формы массива

```python
import numpy as np

a = np.arange(24)

for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    current = a.reshape(shape)
    print(f"shape={current.shape} данные не потерялись: {np.array_equal(a, current.ravel())}")

t = a.reshape(4, 6).T
print()
print("a.reshape(4, 6).T C_CONTIGUOUS:", t.flags["C_CONTIGUOUS"])
```

![Скриншот 1](screenshots/5(1).png)
![Скриншот 2](screenshots/5(2).png)

## Задание 6. Разница между flatten() и ravel()

```python
import numpy as np

M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()

print("f.base is None:", f.base is None)
print("r.base is not None:", r.base is not None)

f[0] = 999
print()
print("после f[0] = 999, M:")
print(M)

r[1] = 888
print()
print("после r[1] = 888, M:")
print(M)
```

![Скриншот 1](screenshots/6(1).png)
![Скриншот 2](screenshots/6(2).png)

## Задание 7. Broadcasting

```python
import numpy as np

v = np.arange(5)

print("v[:, None]:", v[:, None].shape)
print("v[None, :]:", v[None, :].shape)
print("np.squeeze(v[:, None]):", np.squeeze(v[:, None]).shape)

t = np.arange(6).reshape(2, 3).T
print("np.arange(6).reshape(2, 3).T:", t.shape)
print(t)

s = v[:, None] + v[None, :]
print()
print("v[:, None] + v[None, :]:", s.shape)
print(s)

p = v[:, None] * v[None, :]
print()
print("v[:, None] * v[None, :]:", p.shape)
print(p)
```

![Скриншот 1](screenshots/7(1).png)
![Скриншот 2](screenshots/7(2).png)

## Задание 8. Транспонирование и представления массива

```python
import numpy as np

A = np.arange(6).reshape(2, 3)
B = A.T

print("B.base is not None:", B.base is not None)
print("A.strides:", A.strides)
print("B.strides:", B.strides)

B[0, 1] = 999
print()
print("после B[0, 1] = 999, A:")
print(A)
```

![Скриншот 1](screenshots/8(1).png)
![Скриншот 2](screenshots/8(2).png)

## Задание 9. Матричные и поэлементные операции

```python
import numpy as np

A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)

print("A @ B:", (A @ B).shape)
print(A @ B)
print()

print("A.T @ B.T:", (A.T @ B.T).shape)
print(A.T @ B.T)
print()

print("A * A:", (A * A).shape)
print(A * A)

print()
try:
    print(A * B)
except ValueError as e:
    print("A * B - ошибка:", e)

D1 = np.array([[2, 0], [0, 3]])
D2 = np.array([[4, 0], [0, 5]])
print()

print("D1 * D2:")
print(D1 * D2)
print("D1 @ D2:")
print(D1 @ D2)
print("одинаково:", np.array_equal(D1 * D2, D1 @ D2))
```

![Скриншот 1](screenshots/9(1).png)
![Скриншот 2](screenshots/9(2).png)

## Задание 10. Агрегирующие операции и оси

```python
import numpy as np

M = np.arange(12).reshape(3, 4)
print(M)
print()

print("M.sum(axis=0)   =", M.sum(axis=0))
print("M.sum(axis=1)   =", M.sum(axis=1))
print("M.mean(axis=0)  =", M.mean(axis=0))
print("M.mean(axis=1)  =", M.mean(axis=1))
print("M.argmax(axis=0)=", M.argmax(axis=0))
print("M.argmax(axis=1)=", M.argmax(axis=1))

small = np.array([[1, 2],
                  [10, 20]])

print()
print(small)
print("small.sum(axis=0) =", small.sum(axis=0))
print("small.sum(axis=1) =", small.sum(axis=1))
```

![Скриншот 1](screenshots/10(1).png)
![Скриншот 2](screenshots/10(2).png)