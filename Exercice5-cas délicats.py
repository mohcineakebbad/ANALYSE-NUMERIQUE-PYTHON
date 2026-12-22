import math
def newton_raphson(f, df , x0, tol = 1e-8, nmax = 4):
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
    return x,nmax
f = lambda x: x**3-2*x+2
df = lambda x: 3*x**2-2
print("méthode de newton raphson")
print(newton_raphson(f, df, 0))