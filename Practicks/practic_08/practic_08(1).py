#это первая задача 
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


x_table = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598])


x_test = np.array([0.5, 1.5, 2.5, 3.5])

print(f"{'x':>5} | {'e^x (эталон)':>13} | {'Линейная':>11} | {'Ошибка лин.':>12} | {'Лагранж':>11} | {'Ошибка Лагр.':>12}")
print("-" * 78)

lin_errors = []
lag_errors = []

for x in x_test:
    exact = np.exp(x)
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - exact)
    err_lag = abs(lag - exact)
    lin_errors.append(err_lin)
    lag_errors.append(err_lag)
    print(f"{x:>5.1f} | {exact:>13.6f} | {lin:>11.6f} | {err_lin:>12.2e} | {lag:>11.6f} | {err_lag:>12.2e}")
x_dense = np.linspace(0.0, 4.0, 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(9, 5))
plt.plot(x_dense, np.exp(x_dense), "k--", lw=1.5, label="e^x — истина")
plt.plot(x_dense, y_linear, "b-", lw=1.8, label="Линейная интерполяция")
plt.plot(x_dense, y_lagrange, "r-", lw=1.8, label="Полином Лагранжа")
plt.plot(x_table, y_table, "ko", markersize=7, label="Узлы таблицы")
plt.title("Сравнение линейной интерполяции и полинома Лагранжа для e^x")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

mean_ratio = np.mean(np.array(lin_errors) / np.array(lag_errors))
print(
    f"\n4. Вывод:\n"
    f"Полином Лагранжа оказался точнее линейной интерполяции в среднем в {mean_ratio:.0f} раз.\n"
    f"Наблюдаемая погрешность линейной интерполяции совпадает с теоретической оценкой O(h^2): при шаге h = 1 ошибка близка к e^x / 8.\n"
    f"Небольшое расхождение с теорией связано с тем что значения y в исходной таблице округлены до трёх знаков."
)


#смотрите папку screens(1)