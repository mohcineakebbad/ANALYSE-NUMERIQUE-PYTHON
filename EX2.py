import math
def dichotomie(f, a, b, tol=1e-8, nmax=3):
    if f(a)*f(b) > 0:
        raise ValueError("La racine n'existe pas entre ")
    for k in range(1, nmax+1):
        m = (a+b)/2
        fm = f(m)
        print(k, m, fm, a, b)

        if (b-a)/2 < tol or abs(fm) < tol:
            return m, k
        elif f(a)*f(m) < 0:
            b = m
        else:
            a = m
    return (a+b)/2, k
def point_fixe(g, x0, tol=1e-8, nmax=100):
    x = float(x0)
    for k in range(1, nmax+1):
        xn = g(x)
        print(k, xn, x, abs(xn-x))

        if not math.isfinite(xn):
            raise ValueError("Itere non fini")

        if abs(xn-x) < tol:
            return xn, k
        x = xn
    raise RuntimeError("Convergence non atteinte")
def newton_raphson(f, df , x0, tol = 1e-8, nmax = 100):
    x = float(x0)
    for k in range(1, nmax+1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-14:
            raise ZeroDivisionError("dérivé très petit")
        xn = x - (f(x)/df(x))
        print(k, fx, dfx, xn)
        if not math.isfinite(xn):
         raise ValueError("iteration infinie")
        if abs(xn - x) < tol and abs(f(xn)) < tol:
            return xn , k
        x = xn
    raise RuntimeError("Convergence non atteinte") 
f = lambda x: x**3-x-2
print("méthode de dichotomie")
print(dichotomie(f, 1, 2))
g = lambda x: (x+2)**(1/3)
print("méthode de point fixe")
print(point_fixe(g, 1.5))
df = lambda x: 3*x**2 -1
print("méthode de newton raphson")
print(newton_raphson(f, df, 1.5))