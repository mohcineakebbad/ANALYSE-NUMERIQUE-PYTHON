import math
import matplotlib.pyplot as plt
def dichotomie_history(f, a, b, tol=1e-8, nmax=100):
    if f(a) * f(b) > 0:
        raise ValueError("Pas de changement de signe")
    history = []
    for k in range(1, nmax + 1):
        m = (a + b) / 2.0
        fm = f(m)
        history.append((m, abs(fm)))
        if abs(fm) < tol or (b - a) / 2.0 < tol:
            break
        if f(a) * fm <= 0:
            b = m
        else:
            a = m
    return m, history
def point_fixe_history(f, g, x0, tol=1e-8, nmax=100):
    x = float(x0)
    history = [(x, abs(f(x)))]
    for k in range(1, nmax + 1):
        xn = g(x)
        if not math.isfinite(xn):
            raise ValueError("Itere non fini")
        fxn = f(xn)
        history.append((xn, abs(fxn)))
        if abs(xn - x) < tol and abs(fxn) < tol:
            return xn, history
        x = xn
    raise RuntimeError("Convergence non atteinte")
def newton_history(f, df, x0, tol=1e-8, nmax=100):
    x = float(x0)
    history = [(x, abs(f(x)))]
    for k in range(1, nmax + 1):
        fx = f(x)
        dfx = df(x)
        if abs(fx) < tol:
            return x, history
        if abs(dfx) < 1e-14:
            raise ZeroDivisionError("Derivee trop petite")
        xn = x - fx / dfx
        if not math.isfinite(xn):
            raise ValueError("Itere non fini")
        history.append((xn, abs(f(xn))))
        if abs(xn - x) < tol and abs(f(xn)) < tol:
            return xn, history
        x = xn
    raise RuntimeError("Convergence non atteinte")
f = lambda x: x**3 - x - 2
df = lambda x: 3 * x**2 - 1
g = lambda x: (x + 2)**(1/3)
res_dicho, hist_dicho = dichotomie_history(f, 1.0, 2.0)
res_pf, hist_pf = point_fixe_history(f, g, 1.5)
res_newton, hist_newton = newton_history(f, df, 1.5)
residus_dicho = [h[1] for h in hist_dicho]
residus_pf = [h[1] for h in hist_pf]
residus_newton = [h[1] for h in hist_newton]
print("\n--- Résultats de la dichotomie ---")
print("Racine approchée :", res_dicho)
print("Nombre d'itérations :", len(hist_dicho))
print("Résidu final :", hist_dicho[-1][1])
print("\n--- Résultats du point fixe ---")
print("Racine approchée :", res_pf)
print("Nombre d'itérations :", len(hist_pf) - 1)
print("Résidu final :", hist_pf[-1][1])
print("\n--- Résultats de Newton-Raphson ---")
print("Racine approchée :", res_newton)
print("Nombre d'itérations :", len(hist_newton) - 1)
print("Résidu final :", hist_newton[-1][1])
plt.figure(figsize=(9, 6))
plt.semilogy(range(1, len(residus_dicho) + 1), residus_dicho, 'o-', label='Dichotomie')
plt.semilogy(range(len(residus_pf)), residus_pf, 's-', label='Point Fixe')
plt.semilogy(range(len(residus_newton)), residus_newton, '^--', label='Newton-Raphson')
plt.title(r"Évolution du résidu $|f(x_k)|$ pour $f(x) = x^3 - x - 2$")
plt.xlabel("Nombre d'itérations (k)")
plt.ylabel(r"Résidu $|f(x_k)|$ (échelle log)")
plt.grid(True, which="both", ls="--")
plt.legend()
plt.tight_layout()
plt.show()
