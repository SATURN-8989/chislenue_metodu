import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xx = np.sum(x * x)
    sum_xy = np.sum(x * y)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x ** 2)
    b = (sum_y - a * sum_x) / n
    return a, b

def calc_metrics(x, y, a, b):
    y_pred = a * x + b
    residuals = y - y_pred
    ss_res = np.sum(residuals ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(ss_res / len(x))
    return y_pred, residuals, r2, rmse

rng = np.random.default_rng(0)
n = 30
x = rng.uniform(0, 10, n)
y = 3.0 * x + 2.0 + rng.normal(0, 1.5, n)
y[15] += 20.0

a_with, b_with = least_squares_linear(x, y)
yp_with, res_with, r2_with, rmse_with = calc_metrics(x, y, a_with, b_with)


x_clean = np.delete(x, 15)
y_clean = np.delete(y, 15)
a_clean, b_clean = least_squares_linear(x_clean, y_clean)
yp_clean, res_clean, r2_clean, rmse_clean = calc_metrics(x_clean, y_clean, a_clean, b_clean)

print("Таблица сравнения МНК с выбросом и без выброса")
print(f"{'Случай':<14} | {'a':>8} | {'b':>8} | {'R²':>8} | {'RMSE':>8}")
print("-" * 58)
print(f"{'С выбросом':<14} | {a_with:>8.4f} | {b_with:>8.4f} | {r2_with:>8.4f} | {rmse_with:>8.4f}")
print(f"{'Без выброса':<14} | {a_clean:>8.4f} | {b_clean:>8.4f} | {r2_clean:>8.4f} | {rmse_clean:>8.4f}")
print(f"{'Истина':<14} | {3.0:>8.1f} | {2.0:>8.1f} | {'—':>8} | {1.5:>8.1f}")


fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Задача 1: Линейная аппроксимация с выбросом", fontsize=14)
x_line = np.linspace(0, 10, 100)
axes[0, 0].scatter(x, y, color="crimson", alpha=0.8)
axes[0, 0].plot(x_line, a_with * x_line + b_with, "r-", lw=2, label="МНК")
axes[0, 0].plot(x_line, 3.0 * x_line + 2.0, "k--", lw=1.5, label="Истина")
axes[0, 0].set_title("Прямая с выбросом")
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].legend()


axes[0, 1].scatter(yp_with, res_with, color="crimson", alpha=0.8)
axes[0, 1].axhline(0, color="black", lw=1, linestyle="--")
axes[0, 1].set_title("Остатки (с выбросом)")
axes[0, 1].grid(True, alpha=0.3)


axes[1, 0].scatter(x_clean, y_clean, color="royalblue", alpha=0.8)
axes[1, 0].plot(x_line, a_clean * x_line + b_clean, "b-", lw=2, label="МНК")
axes[1, 0].plot(x_line, 3.0 * x_line + 2.0, "k--", lw=1.5, label="Истина")
axes[1, 0].set_title("Прямая без выброса")
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].legend()


axes[1, 1].scatter(yp_clean, res_clean, color="royalblue", alpha=0.8)
axes[1, 1].axhline(0, color="black", lw=1, linestyle="--")
axes[1, 1].set_title("Остатки (без выброса)")
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()


print(
    "\n6. Вывод:\n"
    "Всего одна точка с выбросом заметно исказила оба коэффициента (a и b) и увеличила RMSE более чем вдвое.\n"
    "Это подтверждает ожидание: поскольку МНК минимизирует квадраты остатков крупная ошибка в квадрате «перетягивает» прямую на себя и резко выделяется на графике остатков.\n"
    "Уменьшить влияние выбросов можно удалив аномальную точку после проверки графика остатков или применив устойчивый (robust) МНК."
)

