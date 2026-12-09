import cmath

def f(x):
    return x**4 - 3 * x**3 + x**2 + x + 1

def df(x):
    return 4 * x**3 - 9 * x**2 + 2 * x + 1

def fmt(z):
    z = complex(z)
    return f"{z.real:.6f} {z.imag:+.6f}i"

def muller(f, x0, x1, x2, tol=1e-6, n_max=100):
    history = []
    for i in range(n_max):
        h0 = x1 - x0
        h1 = x2 - x1
        d0 = (f(x1) - f(x0)) / h0
        d1 = (f(x2) - f(x1)) / h1

        a = (d1 - d0) / (h1 + h0)
        b = a * h1 + d1
        c = f(x2)

        disc = cmath.sqrt(b * b - 4 * a * c)     
        if abs(b + disc) > abs(b - disc):         
            den = b + disc
        else:
            den = b - disc

        x3 = x2 - 2 * c / den
        history.append(x3)
        if abs(x3 - x2) < tol:
            break
        x0, x1, x2 = x1, x2, x3
    return history


# ---------- Other methods (for comparison) ----------
def bisection(f, a, b, tol=1e-6, n_max=100):
    history = []
    for i in range(n_max):
        c = (a + b) / 2
        history.append(c)
        if abs(f(c)) < tol or (b - a) < tol:
            break
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return history


def false_position(f, a, b, tol=1e-6, n_max=100):
    history = []
    for i in range(n_max):
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        history.append(c)
        if abs(f(c)) < tol:
            break
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return history


def newton(f, df, x0, tol=1e-6, n_max=100):
    history = []
    x = x0
    for i in range(n_max):
        x_new = x - f(x) / df(x)
        history.append(x_new)
        if abs(x_new - x) < tol:
            break
        x = x_new
    return history


def secant(f, x0, x1, tol=1e-6, n_max=100):
    history = []
    for i in range(n_max):
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        history.append(x2)
        if abs(x2 - x1) < tol:
            break
        x0, x1 = x1, x2
    return history


# ---------- 1. Complex root with Muller (real starting points!) ----------
print("=== Muller: complex root, start x0=-1, x1=-0.5, x2=0 ===")
history = muller(f, -1, -0.5, 0)
print(f"{'n':>2} {'x_n':>26} {'|f(x_n)|':>12}")
for i, x in enumerate(history, start=1):
    print(f"{i:>2} {fmt(x):>26} {abs(f(x)):>12.2e}")

z = history[-1]
print(f"\nComplex root:     x = {fmt(z)}")
print(f"Conjugate root:   x = {fmt(z.conjugate())}")
print(f"Check |f(x)| = {abs(f(z)):.1e}")

# ---------- 2. All four roots with Muller ----------
print("\n=== Muller: all roots ===")
for start in [(-1, -0.5, 0), (1, 1.5, 2), (2, 2.5, 3)]:
    h = muller(f, *start)
    print(f"start {start}:  x = {fmt(h[-1])},  iterations: {len(h)}")

# ---------- 3. Comparison: real root in [1, 2] ----------
print("\n=== Comparison: real root in [1, 2], tol = 1e-6 ===")
results = {
    "Bisection [1, 2]":       bisection(f, 1, 2),
    "False position [1, 2]":  false_position(f, 1, 2),
    "Newton x0 = 1.5":        newton(f, df, 1.5),
    "Secant x0=1, x1=2":      secant(f, 1, 2),
    "Muller 1, 1.5, 2":       muller(f, 1, 1.5, 2),
}
print(f"{'method':<24} {'root':>26} {'iter':>5}")
for name, h in results.items():
    print(f"{name:<24} {fmt(h[-1]):>26} {len(h):>5}")

print("\n=== Complex root: who can find it? ===")
h = newton(f, df, 0)
print(f"Newton, real x0 = 0:             x = {fmt(h[-1])}, iterations: {len(h)}")
h = newton(f, df, -0.5 + 0.5j)
print(f"Newton, complex x0 = -0.5+0.5i:  x = {fmt(h[-1])}, iterations: {len(h)}")
h = muller(f, -1, -0.5, 0)
print(f"Muller, real x0, x1, x2:         x = {fmt(h[-1])}, iterations: {len(h)}")
