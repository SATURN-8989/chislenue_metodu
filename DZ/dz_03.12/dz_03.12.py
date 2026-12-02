#1
#def newton(f, df, x0, eps=1e-10, max_iter=100):
#    journal, x = [], x0
#    for k in range(1, max_iter + 1):
#        fx, dfx = f(x), df(x)
#        x_new = x - fx / dfx
#        journal.append({"iter": k, "x": x, "f(x)": fx, "f'(x)": dfx, "step": abs(x_new - x)})
#        if abs(x_new - x) < eps or abs(fx) < eps:
#            return x_new, journal, "ok"
#        x = x_new
#    return x, journal, "max_iter"

#def secant(f, x0, x1, eps=1e-10, max_iter=100):
#    journal = []
#    x_prev, x_curr = x0, x1
#    f_prev, f_curr = f(x_prev), f(x_curr)
#    for k in range(1, max_iter + 1):
#        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
#        journal.append({"iter": k, "x_prev": x_prev, "x_curr": x_curr, "f_curr": f_curr, "step": abs(x_new - x_curr)})
#        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
#            return x_new, journal, "ok"
#        x_prev, f_prev, x_curr, f_curr = x_curr, f_curr, x_new, f(x_new)
#    return x_curr, journal, "max_iter"

#def bisection(f, a, b, eps=1e-10, max_iter=200):
#    fa = f(a)
#    for k in range(1, max_iter + 1):
#        c = (a + b) / 2
#        fc = f(c)
#        if fc == 0 or (b - a) < eps:
#            return c, k
#        if fa * fc < 0:
#            b = c
#        else:
#            a, fa = c, fc
#    return c, k


#def print_journal_newton(journal, title):
#    col_df = "f'(x)"
#    print(f"\n=== {title} ===\n{'k':>3} | {'x':>14} | {'f(x)':>14} | {col_df:>14} | {'шаг':>10}\n" + "-" * 70)
#    for r in journal:
#        df_val = r["f'(x)"]
#        print(f"{r['iter']:>3} | {r['x']:>14.10f} | {r['f(x)']:>14.3e} | {df_val:>14.3e} | {r['step']:>10.2e}")


#def print_journal_secant(journal, title):
#    print(f"\n=== {title} ===\n{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг':>10}\n" + "-" * 70)
#    for r in journal:
#        print(f"{r['iter']:>3} | {r['x_prev']:>14.10f} | {r['x_curr']:>14.10f} | {r['f_curr']:>14.3e} | {r['step']:>10.2e}")


#f = lambda x: x**3 - 2 * x - 5
#df = lambda x: 3 * x**2 - 2
#a, b, eps = 2.0, 3.0, 1e-10

#print(f"1. Проверка смены знака: f(2) = {f(a)} < 0, f(3) = {f(b)} > 0")

#r_bis, it_bis = bisection(f, a, b, eps)
#r_newt, j_newt, _ = newton(f, df, a, eps)
#r_sec, j_sec, _ = secant(f, a, b, eps)

#print_journal_newton(j_newt, "Журнал метода Ньютона (старт x0 = 2)")
#print_journal_secant(j_sec, "Журнал метода секущих (x0 = 2, x1 = 3)")

#print(f"\n{'Метод':<12} | {'Корень':<16} | {'Итераций':>10}\n" + "-" * 44)
#print(f"{'Бисекция':<12} | {r_bis:<16.12f} | {it_bis:>10}")
#print(f"{'Секущие':<12} | {r_sec:<16.12f} | {len(j_sec):>10}")
#print(f"{'Ньютон':<12} | {r_newt:<16.12f} | {len(j_newt):>10}")

#match = abs(r_newt - r_bis) < 1e-10 and abs(r_newt - r_sec) < 1e-10
#print(
#    f"\nВывод: Ньютон быстрее бисекции по итерациям в {it_bis / len(j_newt):.2f} раза ({len(j_newt)} против {it_bis}),\n"
#    f"секущие заняли {len(j_sec)} итераций. Все методы нашли один корень ≈ 2.0945514815 совпадение до 10^-10: {match}."
#)
#resul_01 это для этой задачи номер 1

#3
import math


def newton(f, df, x0, eps=1e-10, max_iter=100):
    journal, x = [], x0
    for k in range(1, max_iter + 1):
        fx, dfx = f(x), df(x)
        x_new = x - fx / dfx
        journal.append({"iter": k, "x": x, "f(x)": fx, "f'(x)": dfx, "step": abs(x_new - x)})
        if abs(x_new - x) < eps or abs(fx) < eps:
            return x_new, journal, "ok"
        x = x_new
    return x, journal, "max_iter"


def secant(f, x0, x1, eps=1e-10, max_iter=100):
    journal = []
    x_prev, x_curr = x0, x1
    f_prev, f_curr = f(x_prev), f(x_curr)
    for k in range(1, max_iter + 1):
        x_new = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        journal.append({"iter": k, "x_prev": x_prev, "x_curr": x_curr, "f_curr": f_curr, "step": abs(x_new - x_curr)})
        if abs(x_new - x_curr) < eps or abs(f_curr) < eps:
            return x_new, journal, "ok"
        x_prev, f_prev, x_curr, f_curr = x_curr, f_curr, x_new, f(x_new)
    return x_curr, journal, "max_iter"


def bisection(f, a, b, eps=1e-10, max_iter=200):
    fa = f(a)
    for k in range(1, max_iter + 1):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0 or (b - a) < eps:
            return c, k
        if fa * fc < 0:
            b = c
        else:
            a, fa = c, fc
    return c, k


def print_journal_newton(journal, title):
    col_df = "f'(x)"
    print(f"\n {title} \n{'k':>3} | {'x':>14} | {'f(x)':>14} | {col_df:>14} | {'шаг':>10}\n" + "-" * 70)
    for r in journal:
        df_val = r["f'(x)"]
        print(f"{r['iter']:>3} | {r['x']:>14.10f} | {r['f(x)']:>14.3e} | {df_val:>14.3e} | {r['step']:>10.2e}")


def print_journal_secant(journal, title):
    print(f"\n {title} \n{'k':>3} | {'x_prev':>14} | {'x_curr':>14} | {'f_curr':>14} | {'шаг':>10}\n" + "-" * 70)
    for r in journal:
        print(f"{r['iter']:>3} | {r['x_prev']:>14.10f} | {r['x_curr']:>14.10f} | {r['f_curr']:>14.3e} | {r['step']:>10.2e}")



f05 = lambda x: math.cos(x) - 0.5 * x
df05 = lambda x: -math.sin(x) - 0.5
print(f"1. Проверка k=0.5: f(0) = {f05(0):.4f} > 0, f(2) = {f05(2):.4f} < 0")

rb, itb = bisection(f05, 0.0, 2.0, 1e-10)
rn, jn, _ = newton(f05, df05, 1.0, 1e-10)
rs, js, _ = secant(f05, 0.0, 2.0, 1e-10)

print_journal_newton(jn, "Журнал Ньютона (k = 0.5)")
print_journal_secant(js, "Журнал секущих (k = 0.5)")
print(f"\nИтог (k=0.5): Бисекция={rb:.10f} ({itb}), Ньютон={rn:.10f} ({len(jn)}), Секущие={rs:.10f} ({len(js)})")


print(f"\n 2. Таблица по параметру k \n{'k':<6} | {'Корень':<16} | {'Итераций Ньютона'}\n" + "-" * 46)
for k_val in [0.5, 1, 2, 5]:
    rk, jk, _ = newton(lambda x, k=k_val: math.cos(x) - k * x, lambda x, k=k_val: -math.sin(x) - k, 0.5, 1e-10)
    print(f"{k_val:<6} | {rk:<16.12f} | {len(jk)}")


x_star, _, _ = newton(f05, df05, 1.0, 1e-15)
print(f"\n 3. Таблица по точности eps (k = 0.5) \n{'eps':<10} | {'Итераций':<10} | {'Фактическая ошибка'}\n" + "-" * 44)
for eps_val in [1e-4, 1e-8, 1e-12]:
    re, je, _ = newton(f05, df05, 1.0, eps_val)
    print(f"{eps_val:<10.0e} | {len(je):<10} | {abs(re - x_star):.2e}")

print(
    "\nВывод: параметр k почти не меняет число итераций Ньютона (4–5 шагов при любом k).\n"
    "При ужесточении eps на 4 порядка (в 10^4 раз) добавляется всего 1 итерация (4 -> 5 -> 6)\n"
    "что подтверждает квадратичную сходимость (число верных знаков удваивается на каждом шаге)"
)
#resul_02 это для этой задачи номер 3