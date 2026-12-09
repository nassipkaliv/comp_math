import math

def f(x):
    return math.exp(-x) - x

def secant(f, x0, x1, tol=0.0001, n_max=100):
    history = []
    for i in range(n_max):
        f0, f1 = f(x0), f(x1)
        if f1 - f0 == 0:
            print("f(x1) = f(x0). No solution")
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        history.append((x0, x1, x2))
        if abs(x2 - x1) < tol:
            break
        x0, x1 = x1, x2
    return history

history = secant(f, 0, 1, tol=0.0001)

print(f"{'n':>2} {'x_(n-1)':>10} {'x_n':>10} {'f(x_(n-1))':>11} {'f(x_n)':>11} {'x_(n+1)':>10} {'|diff|':>10}")
for i, (x0, x1, x2) in enumerate(history, start=1):
    print(f"{i:>2} {x0:>10.6f} {x1:>10.6f} {f(x0):>11.6f} {f(x1):>11.6f} {x2:>10.6f} {abs(x2 - x1):>10.6f}")

root = history[-1][2]
print(f"\nRoot x = {root:.4f}, iterations: {len(history)}")
print(f"Check: e^(-x) = {math.exp(-root):.4f},  x = {root:.4f}")