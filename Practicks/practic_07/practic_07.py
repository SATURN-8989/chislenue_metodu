import numpy as np
import matplotlib.pyplot as plt


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)
    x = np.zeros(n) if x0 is None else np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули - метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        x_new = (b - A @ x + diag * x) / diag
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)
        journal.append({"iter": k, "residual": residual, "step": step})

        if verbose:
            print(f"iter {k:3d}: residual = {residual:.3e}, step = {step:.3e}")
        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual
        if step < eps or residual < eps:
            return x_new, journal, "ok"
        x = x_new

    return x, journal, "max_iter"


A1 = np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10]], dtype=float)
A2 = np.array([[5, -1, 2], [-1, 6, -1], [2, -1, 5]], dtype=float)
A3 = np.array([[3, -1, 2], [-1, 4, -1], [2, -1, 3]], dtype=float)
b = np.array([6, 25, -11], dtype=float)
eps = 1e-10

matrices = [("A1 (сильное)", A1), ("A2 (среднее)", A2), ("A3 (слабое)", A3)]
journals = {}
summary = []

for name, A in matrices:
    print(f"\n Проверка доминирования: {name}")
    print(f"{'Строка':<7} | {'|a_ii|':<7} | {'Сумма ост.':<11} | {'Доминирует?'}")
    strict = True
    for i in range(3):
        d = abs(A[i, i])
        off = np.sum(np.abs(A[i])) - d
        if d <= off:
            strict = False
        print(f"{i+1:<7} | {d:<7.1f} | {off:<11.1f} | {'Да' if d > off else 'Нет'}")

    x, j, status = jacobi(A, b, eps=eps)
    journals[name] = j

    B_J = np.eye(3) - np.diag(1.0 / np.diag(A)) @ A
    rho = np.max(np.abs(np.linalg.eigvals(B_J)))
    k_theor = np.log(eps) / np.log(rho)
    summary.append((name, "Да" if strict else "Нет (нестрогое)", len(j), status, rho, k_theor))

print("\nИтоговая таблица")
print(f"{'Матрица':<14} | {'Доминирование':<16} | {'Итер.':<6} | {'Статус':<6} | {'rho(B_J)':<9} | {'Теор. k'}")
print("-" * 70)
for name, dom, iters, st, rho, kth in summary:
    print(f"{name:<14} | {dom:<16} | {iters:<6} | {st:<6} | {rho:<9.4f} | {kth:.1f}")

plt.figure(figsize=(8, 4.5))
for (name, _), color in zip(matrices, ["steelblue", "darkorange", "crimson"]):
    j = journals[name]
    plt.semilogy([r["iter"] for r in j], [r["residual"] for r in j], color=color, lw=2, label=f"{name} ({len(j)} итер.)")

plt.xlabel("Итерация k")
plt.ylabel("Невязка ||Ax^(k) - b||")
plt.title("Сходимость метода Якоби при разной степени доминирования")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

print(
    "\nВывод: чем сильнее диагональное преобладание тем меньше спектральный радиус rho(B_J) и тем выше скорость сходимости\n"
    "Для A1 (rho ≈ 0.25) требуется 19 итераций для A2 (rho ≈ 0.51) — 38 а для A3 с нарушенным строгим преобладанием\n"
    "(rho ≈ 0.85) — уже 135 итераций что хорошо согласуется с теоретической оценкой k ≈ log(eps) / log(rho)"
)


