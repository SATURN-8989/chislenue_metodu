import numpy as np
import matplotlib.pyplot as plt

def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

def lagrange(x_nodes, y_nodes, x):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

x_table = np.array([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
y_table = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])


x_test = np.array([0.25, 0.75, 1.25, 1.75, 2.25, 2.75])

print(" Задача 1. Таблица сравнения (шаг h = 0.5)")
print(f"{'x':>5} | {'e^x (эталон)':>13} | {'Линейная':>10} | {'Ошибка лин.':>12} | {'Лагранж':>10} | {'Ошибка Лагр.':>12}")
print("-" * 76)

lin_errs, lag_errs = [], []
for x in x_test:
    exact = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    el, eg = abs(lin - exact), abs(lag - exact)
    lin_errs.append(el)
    lag_errs.append(eg)
    print(f"{x:>5.2f} | {exact:>13.6f} | {lin:>10.6f} | {el:>12.2e} | {lag:>10.6f} | {eg:>12.2e}")


x_dense = np.linspace(0.0, 3.0, 300)
y_lin = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lag = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(8.5, 4.8))
plt.plot(x_dense, np.exp(x_dense), "k--", lw=1.8, label="e^x (эталон)")
plt.plot(x_dense, y_lin, "b-", lw=1.6, label="Линейная интерполяция")
plt.plot(x_dense, y_lag, "r-", lw=1.6, label="Полином Лагранжа")
plt.plot(x_table, y_table, "ko", markersize=6, label="Узлы таблицы")
plt.title("Задача 1: Линейная интерполяция и полином Лагранжа для e^x")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

ratio = np.mean(np.array(lin_errs) / np.array(lag_errs))
print(
    f"\n4. Вывод:\n"
    f"Полином Лагранжа оказался точнее линейной интерполяции в среднем в {ratio:.0f} раз (ошибки порядка 10^-4 против 10^-2..10^-1).\n"
    f"Порядок ошибки линейной интерполяции совпадает с теоретической оценкой O(h^2): при шаге h = 0.5 погрешность в середине отрезка равна ~ e^x * h^2 / 8 = e^x / 32.\n"
    f"Небольшое отклонение от теории связано с округлением значений y в исходной таблице до трёх знаков после запятой."
)

#graf_i_vuvod.png и vuvod.png это к первой задаче 

import numpy as np
import matplotlib.pyplot as plt

def linear_interp(x_nodes, y_nodes, x):
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")

def lagrange(x_nodes, y_nodes, x):
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

x_nodes = np.linspace(-2.0, 2.0, 9)
y_nodes = np.abs(x_nodes)
x_test = np.array([-1.75, -0.75, -0.25, 0.25, 0.75, 1.75])

print("Задача 2. Таблица сравнения для f(x) = |x|")
print(f"{'x':>6} | {'|x| (эталон)':>13} | {'Линейная':>10} | {'Ошибка лин.':>12} | {'Лагранж':>10} | {'Ошибка Лагр.':>12}")
print("-" * 77)

for x in x_test:
    exact = abs(x)
    lin = linear_interp(x_nodes, y_nodes, x)
    lag = lagrange(x_nodes, y_nodes, x)
    print(f"{x:>6.2f} | {exact:>13.6f} | {lin:>10.6f} | {abs(lin - exact):>12.2e} | {lag:>10.6f} | {abs(lag - exact):>12.2e}")

x_dense = np.linspace(-2.0, 2.0, 400)
y_lin = np.array([linear_interp(x_nodes, y_nodes, x) for x in x_dense])
y_lag = np.array([lagrange(x_nodes, y_nodes, x) for x in x_dense])

plt.figure(figsize=(8.5, 4.8))
plt.plot(x_dense, np.abs(x_dense), "k--", lw=1.8, label="|x| (эталон)")
plt.plot(x_dense, y_lin, "b-", lw=1.6, label="Линейная интерполяция")
plt.plot(x_dense, y_lag, "r-", lw=1.6, label="Полином Лагранжа (8-й степени)")
plt.plot(x_nodes, y_nodes, "ko", markersize=6, label="Узлы таблицы (9 шт.)")
plt.title("Задача 2: Интерполяция функции с изломом f(x) = |x|")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()


print(
    "\n5. Объяснение:\n"
    "Функция f(x) = |x| состоит из двух прямых отрезков с изломом в узле x = 0 поэтому кусочно-линейная интерполяция воспроизводит её абсолютно точно (ошибка равна 0) на всём интервале.\n"
    "Полином Лагранжа 8-й степени пытается построить единую гладкую кривую через острый угол в нуле из-за чего возникают сильные осцилляции у краёв отрезка (ошибка достигает ~1.73 при x = +-1.75).\n"
    "Высокая точность полинома Лагранжа гарантируется только для достаточно гладких функций (имеющих непрерывные производные высокого порядка) а для функций с изломами лучше использовать кусочную интерполяцию."
)

#graf_i_vuvod(2).png и obesnenie.png это ко второй задачи 