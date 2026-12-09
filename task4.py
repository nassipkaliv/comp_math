import math

def f(x):
    return 5 * x - math.cos(x) - 3

def df(x):
    return 5 + math.sin(x)

def newton(f, dg, x0, tol=0.001, n_max=100):
    history = []
    x = x0
    for i in range(n_max):
        d = dg(x)
        if d == 0:
            print("Derivative is zero. No solution found.")
            break
        x_new = x - f(x) / d
        history.append((x, x_new))
        if abs(x_new - x) < tol:
            break
        x = x_new
    return history

history = newton(f, df, 0.5, tol=0.0001)

print(f"{'n':>2} {'x_n':>10} {'f(x_n)':>11} {'df(x_n)':>10} {'f/df':>11} {'x_(n+1)':>10} {'|diff|':>10}")
for i, (x, x_new) in enumerate(history):
    fx = f(x)
    dfx = df(x)
    print(f"{i:>2} {x:>10.6f} {fx:>11.6f} {dfx:>10.6f} {fx / dfx:>11.6f} {x_new:>10.6f} {abs(x_new - x):>10.6f}")

root = history[-1][1]
print(f"\nRoot x = {root:.4f}, iterations: {len(history)}")
print(f"Check: 5x = {5 * root:.4f},  cos(x) + 3 = {math.cos(root) + 3:.4f}")