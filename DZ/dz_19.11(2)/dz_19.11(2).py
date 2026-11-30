#1
import time
import numpy as np


def compare_sum(n):
    a = np.random.rand(n)

    t0 = time.perf_counter()
    s_loop = 0.0
    for x in a:
        s_loop += x
    t_loop = time.perf_counter() - t0

    t0 = time.perf_counter()
    s_np = a.sum()
    t_np = time.perf_counter() - t0

    speedup = t_loop / t_np
    return t_loop, t_np, speedup


print(f"{'n':<10} | {'Цикл (сек)':<12} | {'NumPy (сек)':<12} | {'Ускорение':<10}")
print("-" * 52)
for n in [10**5, 10**6, 10**7]:
    tl, tn, sp = compare_sum(n)
    print(f"{n:<10} | {tl:<12.6f} | {tn:<12.6f} | {sp:<9.1f}x")

print(
    "\nВывод: разница становится заметной (>10x) уже при n = 10^5 (ускорение обычно составляет ~100–300x).\n"
    "С ростом n ускорение стабилизируется на высоком уровне, так как накладные расходы на вызов C-функции\n"
    "в NumPy перестают играть роль, а сам цикл выполняется в скомпилированном C-коде без проверки типов на каждом шаге."
)


#2
import math
import time
import numpy as np

n = 10**6
a = np.random.rand(n)

t0 = time.perf_counter()
s = 0.0
s_sq = 0.0
for x in a:
    s += x
    s_sq += x * x
mean_loop = s / n
std_loop = math.sqrt(s_sq / n - mean_loop**2)
t_loop = time.perf_counter() - t0

t0 = time.perf_counter()
mean_np = a.mean()
std_np = a.std()
t_np = time.perf_counter() - t0

diff_mean = abs(mean_loop - mean_np)
diff_std = abs(std_loop - std_np)

print(f"Время цикла: {t_loop:.6f} сек | Время NumPy: {t_np:.6f} сек | Ускорение: {t_loop / t_np:.1f}x")
print(f"Разница mean: {diff_mean:.2e} | Совпадает до 1e-12: {diff_mean < 1e-12}")
print(f"Разница std:  {diff_std:.2e} | Совпадает до 1e-12: {diff_std < 1e-12}")

print(
    "\nВывод: NumPy работает в сотни раз быстрее цикла. На случайных числах из [0, 1] результаты совпадают\n"
    "с точностью выше 1e-12, однако однопроходная формула «в лоб» численно неустойчива при больших сдвигах\n"
    "(когда к числам прибавлена большая константа, из-за вычитания близких чисел теряется точность)."
)

#3
import math
import time
import numpy as np

n = 10**6
a = np.random.rand(n)

t0 = time.perf_counter()
y_loop = np.empty(n)
for i in range(n):
    x = a[i]
    y_loop[i] = math.sin(x) + x * x
t_loop = time.perf_counter() - t0

t0 = time.perf_counter()
y_np = np.sin(a) + a**2
t_np = time.perf_counter() - t0

max_diff = np.max(np.abs(y_loop - y_np))
print(f"Время цикла: {t_loop:.6f} сек | Время NumPy: {t_np:.6f} сек | Ускорение: {t_loop / t_np:.1f}x")
print(f"Максимальное расхождение: {max_diff:.2e}")

print(
    "\nВывод: векторизованное выражение np.sin(a) + a**2 быстрее поэлементного цикла в десятки раз,\n"
    "так как вычисление синуса и возведение в квадрат применяются сразу ко всему непрерывному блоку памяти."
)

#4
import time
import numpy as np

n = 10**6

a = np.random.uniform(-0.5, 1.5, n)

t0 = time.perf_counter()
res_loop = a.copy()
for i in range(n):
    if res_loop[i] < 0:
        res_loop[i] = 0.0
    elif res_loop[i] > 1:
        res_loop[i] = 1.0
t_loop = time.perf_counter() - t0


t0 = time.perf_counter()
res_np = np.clip(a, 0, 1)
t_np = time.perf_counter() - t0

changed_count = np.sum((a < 0) | (a > 1))

print(f"Время цикла: {t_loop:.6f} сек | Время NumPy: {t_np:.6f} сек | Ускорение: {t_loop / t_np:.1f}x")
print(f"Изменено элементов: {changed_count} из {n} ({changed_count / n * 100:.1f}%)")
print(f"Результаты идентичны: {np.array_equal(res_loop, res_np)}")

print(
    "\nВывод: np.clip(a, 0, 1) заменяет громоздкую конструкцию с ветвлениями в одну строчку и работает\n"
    "в сотни раз быстрее, так как в процессоре при этом не происходит промахов предсказания ветвлений (branch misprediction)."
)


#5
import time
import numpy as np

n = 10**5
m = np.random.rand(n, 10)

t0 = time.perf_counter()
result_loop = np.zeros(n)
for i in range(n):
    s = 0.0
    for j in range(10):
        s += m[i, j]
    result_loop[i] = s
t_loop = time.perf_counter() - t0
t0 = time.perf_counter()
result_np = m.sum(axis=1)
t_np = time.perf_counter() - t0

print(f"Время цикла: {t_loop:.6f} сек (SLOC: 6 строк)")
print(f"Время NumPy: {t_np:.6f} сек (SLOC: 1 строка)")
print(f"Ускорение:   {t_loop / t_np:.1f}x | Совпадение: {np.allclose(result_loop, result_np)}")

print(
    "\nВывод: NumPy сокращает объём кода (SLOC) в 6 раз (1 строка вместо вложенных циклов) и ускоряет расчёт\n"
    "в сотни раз, устраняя медленную индексацию m[i, j] на уровне интерпретатора Python."
)


#6
import time
import numpy as np

n = 10**5
m = np.random.rand(n, 10)

t0 = time.perf_counter()
norm_loop = np.empty_like(m)
for j in range(10):
    col_sum = 0.0
    for i in range(n):
        col_sum += m[i, j]
    col_mean = col_sum / n
    for i in range(n):
        norm_loop[i, j] = m[i, j] - col_mean
t_loop = time.perf_counter() - t0

t0 = time.perf_counter()
norm_np = m - m.mean(axis=0)
t_np = time.perf_counter() - t0

print(f"Время цикла: {t_loop:.6f} сек | Время NumPy: {t_np:.6f} сек | Ускорение: {t_loop / t_np:.1f}x")
print(f"Результаты совпадают: {np.allclose(norm_loop, norm_np)}")

print(
    "\nВывод: механизм broadcasting в NumPy автоматически растягивает вектор средних (формы (10,)) на всю матрицу\n"
    "(формы (100000, 10)) без копирования памяти, заменяя двойные циклы на одно быстрое векторное вычитание."
)


#7
import time
import numpy as np

n = 10**6
a = np.random.rand(n)

t0 = time.perf_counter()
max_val_loop = a[0]
max_idx_loop = 0
for i in range(1, n):
    if a[i] > max_val_loop:
        max_val_loop = a[i]
        max_idx_loop = i
t_loop = time.perf_counter() - t0

t0 = time.perf_counter()
max_val_np = a.max()
max_idx_np = a.argmax()
t_np = time.perf_counter() - t0

print(f"Время цикла: {t_loop:.6f} сек | Время NumPy: {t_np:.6f} сек | Ускорение: {t_loop / t_np:.1f}x")
print(f"Цикл:  max = {max_val_loop:.10f}, idx = {max_idx_loop}")
print(f"NumPy: max = {max_val_np:.10f}, idx = {max_idx_np}")

print(
    "\nВывод: встроенные методы редукции a.max() и a.argmax() работают в сотни раз быстрее ручного прохода по массиву,\n"
    "даже несмотря на то, что в NumPy массив просматривается дважды (отдельно для значения и для индекса)."
)
