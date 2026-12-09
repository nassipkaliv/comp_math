import math

def f(x):
    return math.log(x+1) + x**2

def g1(x):
    return math.exp(-x**2) - 1

def dg1(x):
    return -2 * x * math.exp(-x**2)

def g2(x):
    return x - (math.log(x+1) + x**2)

def dg2(x):
    return 1 - 1 / (x + 1) - 2 * x

def g3(x):
    return x + math.log(x+1) + x**2

def dg3(x):
    return 1 + 1 / (x + 1) + 2 * x

def max_abs_derivative(dg, a=0.0, b=1.0, n=100):
    return max(abs(dg(a+ (b - a) * i / n)) for i in range(n + 1))

def fixed_point(g, x0, tol=0.001, n_max=100):
    history = []
    x = x0
    for i in range(n_max):
        x_new = g(x)
        history.append((x, x_new))
        if abs(x_new) > 1e6:          # values blow up -> diverges
            break
        if abs(x_new - x) < tol:
            break
        x = x_new
    return history

forms = {
    "g1 = e^(-x^2) - 1": (g1, dg1),
    "g2 = x - f(x)":     (g2, dg2),
    "g3 = x + f(x)":     (g3, dg3),
}

x0 = 0.5
tol = 0.001
summary = []

for name, (g, dg) in forms.items():
    m = max_abs_derivative(dg)
    print(f"\n=== {name} ===")
    print(f"max |g'(x)| on [0, 1] = {m:.4f}")
    print(f"{'n':>3} {'x_n':>14} {'|x_n - x_(n-1)|':>16}")

    history = fixed_point(g, x0, tol)
    for i, (x, x_new) in enumerate(history, start=1):
        print(f"{i:>3} {x_new:>14.6f} {abs(x_new - x):>16.6f}")

    x_last, x_final = history[-1]
    converged = abs(x_final - x_last) < tol
    summary.append((name, m, len(history), x_final, converged))

print("\n=== Comparison ===")
print(f"{'form':<20} {'max|dg|':>8} {'iter':>5} {'result':>14} {'status':>10}")
for name, m, n, x_final, converged in summary:
    status = "converged" if converged else "diverged"
    print(f"{name:<20} {m:>8.4f} {n:>5} {x_final:>14.6f} {status:>10}")