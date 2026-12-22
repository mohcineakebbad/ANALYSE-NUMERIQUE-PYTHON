import math
def dichotomie(f, a, b, tol, nmax=100):
    if f(a)*f(b) > 0:
        raise ValueError("La racine n'existe pas entre ")

    for k in range(1, nmax+1):
        m = (a+b)/2
        fm = f(m)
        print(k, m, fm, a, b)

        if (b-a)/2 < tol or abs(fm) < tol:
            residu = abs(f(m))
            return m, k, residu
        elif f(a)*f(m) < 0:
            b = m
        else:
            a = m
    m = (a+b)/2
    residu = abs(f(m))
    return m, k, residu
def point_fixe(g, x0, tol, nmax=100):
    x = float(x0)
    for k in range(1, nmax+1):
        xn = g(x)
        print(k, xn, x, abs(xn-x))
        if not math.isfinite(xn):
            raise ValueError("Itere non fini")
        if abs(xn-x) < tol:
            residu = abs(f(xn))
            return xn, k, residu
        x = xn
    raise RuntimeError("Convergence non atteinte")
def newton_raphson(f, df, x0, tol, nmax=100):
    x = float(x0)
    for k in range(1, nmax+1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-14:
            raise ZeroDivisionError("dérivé très petit")
        xn = x - fx/dfx
        print(k, fx, dfx, xn)
        if not math.isfinite(xn):
            raise ValueError("iteration infinie")
        if abs(xn-x) < tol and abs(f(xn)) < tol:
            residu = abs(f(xn))
            return xn, k, residu
        x = xn
    raise RuntimeError("Convergence non atteinte")
f = lambda x: math.cos(x)-x
print("méthode de dichotomie")
print("ɛ = 10**-4", dichotomie(f, 0, 1, 1e-4))
print("ɛ = 10**-6", dichotomie(f, 0, 1, 1e-6))
print("ɛ = 10**-8", dichotomie(f, 0, 1, 1e-8))
g = lambda x: math.cos(x)
print("méthode de point fixe")
print("ɛ = 10**-4", point_fixe(g, 0.5, 1e-4))
print("ɛ = 10**-6", point_fixe(g, 0.5, 1e-6))
print("ɛ = 10**-8", point_fixe(g, 0.5, 1e-8))
df = lambda x: -math.sin(x)-1
print("méthode de newton raphson")
print("ɛ = 10**-4", newton_raphson(f, df, 0.5, 1e-4))
print("ɛ = 10**-6", newton_raphson(f, df, 0.5, 1e-6))
print("ɛ = 10**-8", newton_raphson(f, df, 0.5, 1e-8))