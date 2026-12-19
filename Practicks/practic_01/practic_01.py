import math

def absolute_error(approx, exact):
    """Вычисляет абсолютную погрешность Delta x"""
    return abs(approx - exact)

def relative_error(approx, exact):
    """Вычисляет относительную погрешность delta x"""
    if exact == 0:
        return float('inf') if approx != 0 else 0.0
    return abs(approx - exact) / abs(exact)

def run_test(case_name, approx, exact):
    abs_err = absolute_error(approx, exact)
    rel_err = relative_error(approx, exact)
    print(f"{case_name}")
    print(f"Приближенное значение: {approx}")
    print(f"Точное значение:       {exact}")
    print(f"Абсолютная (Δx):       {abs_err:.2e} ({abs_err})")
    print(f"Относительная (δx):    {rel_err:.2e} ({rel_err})")
    print()

# 1
run_test("Число π и 3.14", 3.14, math.pi)

# 2
run_test("(0.1 + 0.2) против 0.3", 0.1 + 0.2, 0.3)

# 3
items = [0.1] * 1000000
approx_sum = sum(items)
exact_sum = math.fsum(items)
run_test("Сумма миллиона 0.1 (sum против fsum)", approx_sum, exact_sum)

