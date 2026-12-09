def f(x):
    return x**3 - 3 * x + 1

def false_position(f, a, b, eps=1e-6, n_max=100):
    history = []
    if f(a) * f(b) >= 0:
        print("no sign change")
        return history
    for i in range(n_max):
        fa, fb = f(a), f(b)
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        history.append((a, b, fa, fb, c, fc))
        if abs(fc) < eps:
            break
        if fa * fc < 0:
            b = c
        else:
            a = c
    return history

for x in range(-3, 4):
    print(f"f({x:>2}) = {f(x):>4}")

a, b = 0, 1
print(f"\nInterval [{a}, {b}]: f(a) = {f(a)}, f(b) = {f(b)}\n")

history = false_position(f, a, b, n_max=3)

print(f"{'n':>2} {'a':>9} {'b':>9} {'f(a)':>10} {'f(b)':>10} {'c':>9} {'f(c)':>10}")
for i, (a, b, fa, fb, c, fc) in enumerate(history, start=1):
    print(f"{i:>2} {a:>9.6f} {b:>9.6f} {fa:>10.6f} {fb:>10.6f} {c:>9.6f} {fc:>10.6f}")

root = history[-1][4]
print(f"\nRoot after {len(history)} iterations: x = {root:.3f}")