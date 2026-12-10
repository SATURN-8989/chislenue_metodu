#это вторая задача
import numpy as np
import matplotlib.pyplot as plt

def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result

def f(x):
    return 1.0 / (1.0 + 25.0 * x**2)

x_dense = np.linspace(-1.0, 1.0, 500)
y_true = f(x_dense)

n_values = [4, 8, 12, 16]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes = axes.ravel()

print("Таблица максимальной ошибки интерполяции (Феномен Рунге)")
print(f"{'n':<6} | {'Узлов (n+1)':<13} | {'Максимальная ошибка'}")
print("-" * 44)

for idx, n in enumerate(n_values):
    
    x_nodes = np.linspace(-1.0, 1.0, n + 1)
    y_nodes = f(x_nodes)

    y_lagrange = np.array([lagrange(x_nodes, y_nodes, x) for x in x_dense])

    max_err = np.max(np.abs(y_lagrange - y_true))
    print(f"{n:<6} | {n + 1:<13} | {max_err:.6e}")

    ax = axes[idx]
    ax.plot(x_dense, y_true, "k--", lw=1.5, label="f(x) = 1/(1+25x²) — истина")
    ax.plot(x_dense, y_lagrange, "r-", lw=1.5, label=f"Полином Лагранжа (n={n})")
    ax.plot(x_nodes, y_nodes, "ko", markersize=5, label=f"Узлы ({n+1} шт.)")
    ax.set_title(f"n = {n} (узлов: {n+1}, макс. ошибка: {max_err:.2e})")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_ylim(-1.5, 2.5)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

plt.tight_layout()
plt.show()

print(
    "\n5. Объяснение (вывод):\n"
    "При росте числа узлов n максимальная ошибка у краёв отрезка начинает резко расти вместо того, чтобы уменьшаться\n"
    "что опровергает ожидание «чем больше узлов тем точнее». Это явление называется феноменом Рунге.\n"
    "Избежать его можно с помощью неравномерных узлов Чебышёва или кусочно-полиномиальной интерполяции (сплайнов)"
)

#смотрите папку screens(2)