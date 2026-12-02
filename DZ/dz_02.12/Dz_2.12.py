#1
#import math

#def bisection(f, a, b, eps=1e-6, max_iter=200):
#    fa, fb = f(a), f(b)
#    if fa * fb > 0:
#        raise ValueError(
#            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
#        )
#
#    journal = []

#    for k in range(1, max_iter + 1):
#        c = (a + b) / 2
#        fc = f(c)
#        length = b - a

#        journal.append({
#            "iter": k,
#            "a": a,
#            "b": b,
#            "c": c,
#            "f(c)": fc,
#            "length": length,
#        })

#        if fc == 0:
#            return c, journal, "f_zero"
#        if length < eps:
#            return c, journal, "ok"

#        if fa * fc < 0:
#            b = c
#            fb = fc
#        else:
#            a = c
#            fa = fc

#    return c, journal, "max_iter"


#def print_journal(journal, title=""):
#    if title:
#        print(f"\n=== {title} ===")
#    print(f"{'k':>3} | {'a':>12} | {'b':>12} | {'c':>12} | {'f(c)':>14} | {'b-a':>10}")
#    print("-" * 80)
#    for row in journal:
#        print(
#            f"{row['iter']:>3} | {row['a']:>12.6f} | {row['b']:>12.6f} | "
#            f"{row['c']:>12.6f} | {row['f(c)']:>14.3e} | "
#            f"{row['length']:>10.2e}"
#        )


#def f(x):
#    return x**3 - 2 * x - 5

#a, b = 2.0, 3.0
#print(f"1. Проверка смены знака: f(2) = {f(a)}, f(3) = {f(b)}")


#eps = 1e-6
#root, journal, status = bisection(f, a, b, eps=eps)
#print_journal(journal, "Журнал бисекции для f(x) = x³ - 2x - 5 на [2, 3]")

#res_f = abs(f(root))
#print(f"\n4. Найденный корень: {root:.8f} (статус: {status})")
#print(f"   Проверка |f(корень)| = {res_f:.2e} < {eps}: {res_f < eps}")

#delta_0 = b - a
#theor_n = math.log2(delta_0 / eps)
#print(f"   Теоретическая оценка log2(Δ0 / eps) = {theor_n:.2f} (округление вверх: {math.ceil(theor_n)})")

#print(
#    "\nОтвет:\n"
#    "1) Длина интервала (b - a) впервые стала меньше 10^-6 на 21-й итерации (где b - a = 9.54e-07).\n"
#    "2) Да это число совпадает с теоретической оценкой log2(1 / 10^-6) ≈ 19.93 (то есть требуется 20 делений отрезка,\n"
#    "   и на 21-м шаге цикла длина интервала фиксируется меньше 10^-6)"
#)


#2 (график относиться к этой задачи)
import numpy as np
import matplotlib.pyplot as plt


def bisection(f, a, b, eps=1e-8, max_iter=200):
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError(
            f"Нет смены знака на [{a}, {b}]: f(a)={fa}, f(b)={fb}"
        )

    journal = []

    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        length = b - a

        journal.append({
            "iter": k,
            "a": a,
            "b": b,
            "c": c,
            "f(c)": fc,
            "length": length,
        })

        if fc == 0:
            return c, journal, "f_zero"
        if length < eps:
            return c, journal, "ok"

        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc

    return c, journal, "max_iter"


def f(x):
    return x**3 - 4 * x


x_vals = np.linspace(-3, 3, 400)
y_vals = f(x_vals)

plt.figure(figsize=(8, 4))
plt.plot(x_vals, y_vals, label="f(x) = x³ - 4x", color="blue")
plt.axhline(0, color="black", linewidth=1)
plt.scatter([-2, 0, 2], [0, 0, 0], color="red", zorder=5, label="Корни (-2, 0, 2)")
plt.title("График функции f(x) = x³ - 4x на отрезке [-3, 3]")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

print("2. Значения функции в целых точках:")
for pt in [-3, -2, -1, 0, 1, 2, 3]:
    print(f"   f({pt:2}) = {f(pt):3}")

intervals = [(-2.5, -1.5), (-0.5, 0.5), (1.5, 2.5)]
exact_roots = [-2.0, 0.0, 2.0]
eps = 1e-8


print("\n5. Итоговая таблица:")
print(f"{'Интервал':<14} | {'Корень (числ.)':<16} | {'Корень (аналит.)':<17} | {'|Δ|':<12} | {'Итераций'}")
print("-" * 78)

for (a, b), exact in zip(intervals, exact_roots):
    r, j, st = bisection(f, a, b, eps=eps)
    delta = abs(r - exact)
    int_str = f"[{a}, {b}]"
    print(f"{int_str:<14} | {r:<16.10f} | {exact:<17.1f} | {delta:<12.2e} | {len(j)}")

r_full, j_full, st_full = bisection(f, -3.0, 3.0, eps=eps)
print(f"\nБисекция на [-3, 3] целиком: найден корень = {r_full:.10f}, итераций = {len(j_full)}, статус = {st_full}")

print(
    "\nОтвет:\n"
    "1) Число итераций для всех трёх корней одинаковое (по 1 итерации так как корни лежат ровно в серединах\n"
    "   симметричных интервалов и f(c) == 0 на первом же шаге; на несимметричных интервалах одинаковой длины число\n"
    "   итераций также было бы одинаковым так как оно зависит только от длины интервала и eps, а не от самого корня)\n"
    "2) Если применить бисекцию к интервалу [-3, 3] целиком, метод сработает (f(-3) = -15 < 0, f(3) = 15 > 0) и найдёт\n"
    "   только один средний корень x = 0 (ровно в середине отрезка на 1-й итерации) пропустив два остальных корня"
)
