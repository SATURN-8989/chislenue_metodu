#задача 1
import numpy as np

def rect_left(y, h):
    return h * np.sum(y[:-1])

def rect_right(y, h):
    return h * np.sum(y[1:])

def rect_middle(f, x, h):
    mids = x[:-1] + h / 2.0
    return h * np.sum(f(mids))

def trapezoid(y, h):
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])

def calc_table(h):
    x = np.arange(0.0, 2.0 + h / 2.0, h)
    funcs = [
        ("x", lambda t: t, 2.0),
        ("x^2", lambda t: t**2, 8.0 / 3.0),
        ("e^x", lambda t: np.exp(t), np.exp(2.0) - 1.0),
    ]
    results = {}
    print(f"\nТаблица абсолютных ошибок при h = {h}")
    print(f"{'Функция':<10} | {'левые':<12} | {'правые':<12} | {'средние':<12} | {'трапеции':<12}")
    print("-" * 68)

    for name, f, exact in funcs:
        y = f(x)
        e_l = abs(rect_left(y, h) - exact)
        e_r = abs(rect_right(y, h) - exact)
        e_m = abs(rect_middle(f, x, h) - exact)
        e_t = abs(trapezoid(y, h) - exact)
        results[name] = (e_l, e_r, e_m, e_t)
        print(f"{name:<10} | {e_l:<12.6e} | {e_r:<12.6e} | {e_m:<12.6e} | {e_t:<12.6e}")

    return results


err_01 = calc_table(0.1)

err_005 = calc_table(0.05)

print("\n3. Во сколько раз уменьшилась ошибка при переходе от h = 0.1 к h = 0.05")
print(f"{'Функция':<10} | {'левые':<12} | {'правые':<12} | {'средние':<12} | {'трапеции':<12}")
print("-" * 68)
for name in ["x", "x^2", "e^x"]:
    ratios = []
    for e1, e2 in zip(err_01[name], err_005[name]):
        ratios.append(f"{e1 / e2:.2f}x" if e2 > 1e-15 else "точно (0)")
    print(f"{name:<10} | {ratios[0]:<12} | {ratios[1]:<12} | {ratios[2]:<12} | {ratios[3]:<12}")


print(
    "\n4. Вывод:\n"
    "На линейной функции x методы средних прямоугольников и трапеций дают точный результат (ошибка ~ 0) а левые и правые ошибаются.\n"
    "На кривых x^2 и e^x преимущество трапеций и средних прямоугольников очевидно их погрешность на несколько порядков меньше.\n"
    "Уменьшение шага вдвое совпадает с теорией: у левых и правых ошибка падает в 2 раза (O(h)) а у средних и трапеций — в 4 раза (O(h^2))."
)



