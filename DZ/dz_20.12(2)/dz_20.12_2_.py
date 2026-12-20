#1
import numpy as np
import matplotlib.pyplot as plt

def least_squares_linear(x, y):
    n = len(x)
    sx, sy = np.sum(x), np.sum(y)
    sxx, sxy = np.sum(x * x), np.sum(x * y)
    a = (n * sxy - sx * sy) / (n * sxx - sx ** 2)
    b = (sy - a * sx) / n
    return a, b

def weighted_ls_linear(x, y, w):
    sw = np.sum(w)
    swx, swy = np.sum(w * x), np.sum(w * y)
    swxx, swxy = np.sum(w * x * x), np.sum(w * x * y)
    a = (sw * swxy - swx * swy) / (sw * swxx - swx ** 2)
    b = (swy - a * swx) / sw
    return a, b

def metrics_1d(x, y, a, b):
    yp = a * x + b
    res = y - yp
    ss_res = np.sum(res ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    return yp, res, 1.0 - ss_res / ss_tot, np.sqrt(ss_res / len(x))


rng1 = np.random.default_rng(3)
n1 = 25
x1 = rng1.uniform(0.0, 10.0, n1)
noise1 = rng1.normal(0.0, 0.5, 10)
noise2 = rng1.normal(0.0, 3.0, 15)
y1 = 4.0 * x1 - 1.0 + np.concatenate([noise1, noise2])

a_ols, b_ols = least_squares_linear(x1, y1)
yp_ols, res_ols, r2_ols, rmse_ols = metrics_1d(x1, y1, a_ols, b_ols)

sigmas = np.concatenate([np.full(10, 0.5), np.full(15, 3.0)])
weights = 1.0 / (sigmas ** 2)
a_wls, b_wls = weighted_ls_linear(x1, y1, weights)
yp_wls, res_wls, r2_wls, rmse_wls = metrics_1d(x1, y1, a_wls, b_wls)

print("Задача 1. Взвешенный МНК: таблица сравнения")
print(f"{'Метод':<18} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
print("-" * 62)
print(f"{'Обычный МНК':<18} | {a_ols:>8.4f} | {b_ols:>8.4f} | {r2_ols:>8.4f} | {rmse_ols:>8.4f}")
print(f"{'Взвешенный МНК':<18} | {a_wls:>8.4f} | {b_wls:>8.4f} | {r2_wls:>8.4f} | {rmse_wls:>8.4f}")
print(f"{'Истина':<18} | {4.0:>8.1f} | {-1.0:>8.1f} | {'-':>8} | {'-':>8}")

fig1, ax1 = plt.subplots(1, 3, figsize=(15, 4.5))
fig1.suptitle("Задача 1: Обычный и взвешенный МНК", fontsize=13)
x_grid = np.linspace(0.0, 10.0, 100)

ax1[0].scatter(x1[:10], y1[:10], marker="o", color="seagreen", s=55, label="Точные (sigma=0.5)")
ax1[0].scatter(x1[10:], y1[10:], marker="^", color="coral", s=55, label="Шумные (sigma=3.0)")
ax1[0].plot(x_grid, 4.0 * x_grid - 1.0, "k--", lw=1.5, label="Истина (4x - 1)")
ax1[0].plot(x_grid, a_ols * x_grid + b_ols, "r-", lw=1.8, label="Обычный МНК")
ax1[0].plot(x_grid, a_wls * x_grid + b_wls, "b-", lw=1.8, label="Взвешенный МНК")
ax1[0].set_title("Аппроксимация")
ax1[0].set_xlabel("x")
ax1[0].set_ylabel("y")
ax1[0].grid(True, alpha=0.3)
ax1[0].legend(fontsize=8)

ax1[1].scatter(yp_ols[:10], res_ols[:10], marker="o", color="seagreen", label="sigma=0.5")
ax1[1].scatter(yp_ols[10:], res_ols[10:], marker="^", color="coral", label="sigma=3.0")
ax1[1].axhline(0, color="k", ls="--", lw=1)
ax1[1].set_title("Остатки: Обычный МНК")
ax1[1].set_xlabel("Прогноз y_pred")
ax1[1].set_ylabel("Остаток")
ax1[1].grid(True, alpha=0.3)

ax1[2].scatter(yp_wls[:10], res_wls[:10], marker="o", color="seagreen", label="sigma=0.5")
ax1[2].scatter(yp_wls[10:], res_wls[10:], marker="^", color="coral", label="sigma=3.0")
ax1[2].axhline(0, color="k", ls="--", lw=1)
ax1[2].set_title("Остатки: Взвешенный МНК")
ax1[2].set_xlabel("Прогноз y_pred")
ax1[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print(
    "\n7. Вывод (Задача 1):\n"
    "На данной конкретной выборке (seed = 3) обычный МНК случайно оказался чуть ближе к истинным параметрам (4.0 и -1.0) однако в среднем взвешенный МНК даёт более точную оценку.\n"
    "Он разумнее при разной точности измерений так как присваивает веса w_i = 1 / sigma_i^2, доверяя точным точкам в 36 раз сильнее, чем сильно зашумленным.\n"
    "В основе метода лежит допущение о гетероскедастичности — известной различной дисперсии шума sigma_i^2 в разных наблюдениях."
)

print("\n" + "=" * 75 + "\n")

#graf_i_reshenie(1).png и vuvod.png относяться к первой задачи 

#3
rng3 = np.random.default_rng(5)
n3 = 100
x1_m = rng3.uniform(0.0, 5.0, n3)
x2_m = rng3.uniform(0.0, 5.0, n3)
eps_m = rng3.normal(0.0, 1.0, n3)
y_m = 2.0 * x1_m + 3.0 * x2_m + 4.0 + eps_m

X = np.column_stack([np.ones(n3), x1_m, x2_m])
beta_mnk = np.linalg.solve(X.T @ X, X.T @ y_m)
beta_lstsq = np.linalg.lstsq(X, y_m, rcond=None)[0]
beta_true = np.array([4.0, 2.0, 3.0])


print("Задача 3. Многомерная линейная регрессия: таблица коэффициентов ===")
print(f"{'Коэффициент':<12} | {'МНК':>10} | {'NumPy':>10} | {'Истина':>8} | {'Ошибка (|МНК-Ист|)'}")
print("-" * 68)
names = ["beta_0", "beta_1", "beta_2"]
for name, bm, bn, bt in zip(names, beta_mnk, beta_lstsq, beta_true):
    print(f"{name:<12} | {bm:>10.4f} | {bn:>10.4f} | {bt:>8.1f} | {abs(bm - bt):>12.4f}")

y_pred_m = X @ beta_mnk
res_m = y_m - y_pred_m
r2_m = 1.0 - np.sum(res_m ** 2) / np.sum((y_m - y_m.mean()) ** 2)
rmse_m = np.sqrt(np.mean(res_m ** 2))
print(f"\n5. Метрики качества: R^2 = {r2_m:.4f}, RMSE = {rmse_m:.4f} (теоретический шум sigma = 1.0)")

fig3, ax3 = plt.subplots(1, 2, figsize=(12, 4.8))
fig3.suptitle("Задача 3: Многомерная линейная регрессия", fontsize=13)

ax3[0].scatter(y_pred_m, y_m, alpha=0.75, color="steelblue", label="Наблюдения")
lims = [min(y_pred_m.min(), y_m.min()), max(y_pred_m.max(), y_m.max())]
ax3[0].plot(lims, lims, "r--", lw=1.8, label="Идеал y = y_pred")
ax3[0].set_title(f"Прогноз vs Наблюдение (R^2 = {r2_m:.3f})")
ax3[0].set_xlabel("Прогноз y_pred")
ax3[0].set_ylabel("Наблюдение y")
ax3[0].grid(True, alpha=0.3)
ax3[0].legend()

ax3[1].scatter(y_pred_m, res_m, alpha=0.75, color="darkorange")
ax3[1].axhline(0, color="k", ls="--", lw=1.2)
ax3[1].set_title(f"График остатков (RMSE = {rmse_m:.3f})")
ax3[1].set_xlabel("Прогноз y_pred")
ax3[1].set_ylabel("Остаток y - y_pred")
ax3[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print(
    "\n8. Вывод (Задача 3):\n"
    "МНК естественно обобщается на любое число факторов за счет записи системы в матричном виде y = X * beta.\n"
    "Формула beta = (X^T X)^(-1) X^T y работает без изменений так как условие равенства нулю градиента суммы квадратов невязок справедливо для матрицы X любого размера.\n"
    "Первый столбец из единиц в матрице X отвечает за свободный член beta_0 (смещение прямой/плоскости относительно начала координат).\n"
    "Без этого столбца модель была бы вынуждена проходить строго через точку (0, 0, 0), что сильно исказило бы коэффициенты наклона beta_1 и beta_2."
)

#graf_i_reshenie(2).png и vuvod(2).png относяться к третий задачи 