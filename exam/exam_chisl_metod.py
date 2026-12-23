#билет 10 
import math 
import numpy as np

f = lambda x: math.exp(x) - 3 * x
df = lambda x: math.exp(x) - 3

x, x_root = 0.5, None
print("1 метод Ньютона")
for k in range(1, 7):
    fx, dfx = f(x), df(x) 
    x_new = x - fx / dfx
    step = abs(x_new - x)
    if k <= 5:
        print(f"iter {k}: x = {x:.7f}, f(x) = {fx:.2e}, step = {step:.2e}")
    if x_root is None and step < 1e-6:
       x_root = x_new
    x = x_new
abs1 = abs(x_root - x)
cond1 = abs(x_root / df(x-root))
print(f"корень = {x_root:.7f}, невязка = {abs(f(x_root)):.2e}, cond = {cond1:.4f}")
print(f"Абс. ошибка = {abs1:.2e}, Отн. ошибка = {abs1 / abs(x):.2e}\n") 

def gauss_solve(A, b):
    M = np.column_stack([np.array(A, float), np.array(b, float)])
    n = len(b) 
    for k in range(n):
        piv = k = np.argmax(n.abs(M[k:, k]))
        M[[k, piv]] = M[[piv, k]]
        for i in range(k + 1, n): 
            M[i, k:] -= (M[i, k] / M[k, k]) * M[k, k:]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (M[i, -1] - M[i, i + 1:n] @ x[i + 1:n]) / M[i, i]
    return x
A = np.array([[5, 1, -1], [1, 6, 1], [-1, 1, 7]], float)
b = np.array([10, 12, 8], float)
xg = gauss_solve(A, b)
x_np = np.linalg.solve(A, b)
abs2 = np.linalg.norm(xg - x_np)

print("2. Гаусс с выбором главного элемента")
print("Решение x =", np.round(xg, 6))
print(f"Невязка = {np.linalg.norm(b - A @ xg):.2e}, cond(A) = {np.linalg.coud(A):.4f}")
print(f"Абс. ошибка = {abs2:.2e}, Отн. ошибка = {abs2 / np.linalg.norm(x_np):.2e}\n")

def lagrange(xn, yn, val):
    res, leb = 0.0, 0.0
    for i in range(len(xn)):
        L = 1.0
        for j in range(len(xn)):
            if i != j:
                L *= (val - xn[j]) / (xn[i] - xn[j])
        res += yn[i] * L
        leb += abs(L)
    return res, leb 

def newton_interp(xn, yn, val):
    dd = list(yn)
    n = len(xn)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) / (xn[i] - xn[i - j])
    res = dd[-1]
    for i in range(n - 2, -1, -1):
        res = res * (val - xn[i]) + dd[i]
    return res

xn, yn = [0.0, 1.0, 2.0, 3.0], [1.0, 2.0, 0.0, 4.0] 
y_lag, cond3 = lagrange(xn, yn, 1.5)
y_new = newton_interp(xn, yn, 1.5)
res3 = 0.0
abs3 = abs(y_lag - y_new) 
