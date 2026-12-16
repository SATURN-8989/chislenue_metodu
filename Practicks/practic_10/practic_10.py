import numpy as np
import matplotlib.pyplot as plt

def forward_diff(y, h):
    """Правая разность: (y[i+1] - y[i]) / h."""
    res = np.full_like(y, np.nan)
    res[:-1] = (y[1:] - y[:-1]) / h
    return res

def backward_diff(y, h):
    """Левая разность: (y[i] - y[i-1]) / h."""
    res = np.full_like(y, np.nan)
    res[1:] = (y[1:] - y[:-1]) / h
    return res

def central_diff(y, h):
    """Центральная разность: (y[i+1] - y[i-1]) / (2h)."""
    res = np.full_like(y, np.nan)
    res[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    return res

def calc_errors(h):
    t = np.arange(0.0, np.pi + h / 2, h)
    y = np.sin(t)
    dy_true = np.cos(t)

    
    dy_fwd = forward_diff(y, h)
    dy_bwd = backward_diff(y, h)
    dy_cen = central_diff(y, h)

    
    err_fwd = np.nanmean(np.abs(dy_fwd - dy_true))
    err_bwd = np.nanmean(np.abs(dy_bwd - dy_true))
    err_cen = np.nanmean(np.abs(dy_cen - dy_true))
    return err_fwd, err_bwd, err_cen


e_fwd_01, e_bwd_01, e_cen_01 = calc_errors(0.1)
e_fwd_005, e_bwd_005, e_cen_005 = calc_errors(0.05)

print(" Таблица средней абсолютной ошибки (пункты 3–4)")
print(f"{'Схема':<14} | {'Ошибка (h=0.1)':<16} | {'Ошибка (h=0.05)':<16} | {'Уменьшилась в':<14} | {'Порядок (теория)'}")
print("-" * 82)
print(f"{'Правая':<14} | {e_fwd_01:<16.6e} | {e_fwd_005:<16.6e} | {e_fwd_01 / e_fwd_005:<13.2f}x | O(h)")
print(f"{'Левая':<14} | {e_bwd_01:<16.6e} | {e_bwd_005:<16.6e} | {e_bwd_01 / e_bwd_005:<13.2f}x | O(h)")
print(f"{'Центральная':<14} | {e_cen_01:<16.6e} | {e_cen_005:<16.6e} | {e_cen_01 / e_cen_005:<13.2f}x | O(h^2)")


h_list = np.array([0.2, 0.1, 0.05, 0.025])
errs_fwd, errs_bwd, errs_cen = [], [], []

for h_val in h_list:
    ef, eb, ec = calc_errors(h_val)
    errs_fwd.append(ef)
    errs_bwd.append(eb)
    errs_cen.append(ec)

errs_fwd = np.array(errs_fwd)
errs_bwd = np.array(errs_bwd)
errs_cen = np.array(errs_cen)

slope_fwd = np.polyfit(np.log(h_list), np.log(errs_fwd), 1)[0]
slope_bwd = np.polyfit(np.log(h_list), np.log(errs_bwd), 1)[0]
slope_cen = np.polyfit(np.log(h_list), np.log(errs_cen), 1)[0]

print("\n Наклон прямых в log-log (пункт 5)")
print(f"Правая схема:      наклон = {slope_fwd:.3f} (теория: 1.0)")
print(f"Левая схема:       наклон = {slope_bwd:.3f} (теория: 1.0)")
print(f"Центральная схема: наклон = {slope_cen:.3f} (теория: 2.0)")


plt.figure(figsize=(8, 5))
plt.loglog(h_list, errs_fwd, "o-", lw=2, label=f"Правая (наклон ~ {slope_fwd:.2f}, O(h))")
plt.loglog(h_list, errs_bwd, "s--", lw=2, label=f"Левая (наклон ~ {slope_bwd:.2f}, O(h))")
plt.loglog(h_list, errs_cen, "^-", lw=2, label=f"Центральная (наклон ~ {slope_cen:.2f}, O(h^2))")
plt.xlabel("Шаг сетки h (log-шкала)")
plt.ylabel("Средняя абсолютная ошибка (log-шкала)")
plt.title("Зависимость ошибки численного дифференцирования от шага h (log-log)")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

ratio_01 = e_fwd_01 / e_cen_01
print(
    f"\n6. Вывод:\n"
    f"Центральная разность оказалась значительно точнее односторонних схем — при шаге h = 0.1 её ошибка меньше примерно в {ratio_01:.0f} раз\n"
    f"При уменьшении шага в 2 раза ошибка правой и левой схем падает в ~2 раза (порядок O(h) наклон примерно 1) а центральной — в ~4 раза (порядок O(h^2) наклон примерно 2)\n"
    f"Это происходит потому что в разложении Тейлора для f(t+h) - f(t-h) чётные степени h (включая главный член погрешности h^2·f''(t)/2) взаимно уничтожаются"
)

