import math 

def f(x):
    return math.exp(x) + math.cos(x)

def g(x):
    return -math.exp(x/2)


def bisection(f, a, b, eps=0.001, n_max=100):
    history = []
    if f(a) * f(b) >= 0:
        return history
    for i in range(n_max):
        c = (a + b) / 2
        fc = f(c)
        history.append((a, b, c, fc))
        if abs(b - a) < eps:
            break
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    return history

def fixed_points(g, x0, tol=0.001, n_max=100):
    history = []
    x = x0
    for i in range(n_max):
        x_new = g(x)
        history.append((x, x_new))
        if abs(x_new - x) < tol:
            break
        x = x_new
    return history


def df(x):
    return math.exp(x) - math.  sin(x)

def newton(f, df, x0, tol=0.001, n_max=100):
    history = []
    x = x0
    for i in range(n_max):
        d = df(x)
        if d == 0:
            print("Derivative is zero. No solution found.")
            break
        x_new = x - f(x) / d
        history.append((x, x_new))
        if abs(x_new - x) < tol:
            break
        x = x_new
    return history

def secent(f, x0, x1, tol=0.001, n_max=100):
    history = []
    for i in range(n_max):
        f0, f1 = f(x0), f(x1)
        if f1 - f0 == 0:
            print("f(x1) = f(x0). No solution found.")
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        history.append((x0, x1, x2))
        if abs(x2 - x1) < tol:
            break
        x0, x1 = x1, x2
    return history


print("Bisection method history:")
history = bisection(f, -2, 0, eps=0.001, n_max=100)
for a, b, c, fc in history:
    print(f"a = {a}, b = {b}, c = {c}, f(c) = {fc}")

print("\nFixed points method history:")
history = fixed_points(g, 0, tol=0.001, n_max=100)
for x, x_new in history:
    print(f"x = {x}, g(x) = {x_new}")

print("\nNewton's method history:")
history = newton(f, df, 0, tol=0.001, n_max=100)
for x, x_new in history:
    print(f"x = {x}, f(x) = {f(x)}, f'(x) = {df(x)}, x_new = {x_new}")

print("\nSecant method history:")
history = secent(f, -2, 0, tol=0.001, n_max=100)
for x0, x1, x2 in history:
    print(f"x0 = {x0}, x1 = {x1}, x2 = {x2}")
