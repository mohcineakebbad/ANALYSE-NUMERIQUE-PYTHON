import math
def dichotomie(f, a, b, tol = 1e-8, nmax = 100):
    if f(a)*f(b)>0:
        raise ValueError("le racine n'existe pas ici ")
    for k in range(1, nmax+1):
     m = (a+b)/2
     fm = f(m)
     print(k, fm, m)
     if (b-a)/2<tol or abs(fm)<tol:
        return m,fm,k
     if f(a)*f(m) <= 0:
        b = m
     else:
        a = m
    return (a+b)/2, nmax
def point_fixe(g, x0, tol = 1e-8, nmax = 100):
    x = float(x0)
    for k in range(1, nmax+1):
       xn = g(x)
       print(k, xn, abs(xn-x))
       if not math.isfinite(xn):
             raise ValueError("iteration infini")
       if abs(xn-x)<tol:
              return xn, k
       x = xn
    raise RuntimeError("Convergence non atteinte")
def newton_raphson(f, df, x0, tol = 1e-8, nmax = 100):
    x = float(x0)
    for k in range(1, nmax+1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx)< 1e-14:
            raise ZeroDivisionError("la dérivé est très petit")
        xn = x - fx/dfx
        print(k, x, f(xn), xn)
        if not math.isfinite(xn):
            raise ValueError("l'itération n'est pas finie")
        if abs(xn-x)<tol and abs(f(xn))<tol:
            return xn,k
        x = xn
    raise RuntimeError("Convergence non atteinte")

f = lambda x: math.exp(-x) - x
print("méthode de dichotomie")
print(dichotomie(f, 0, 1))

g = lambda x: math.exp(-x)
print("méthode de point fixe")
print(point_fixe(g, 0.5))

df = lambda x: -math.exp(-x) - 1
print("méthode de newton raphson")
print(newton_raphson(f, df, 0.5))
       
    


     
    
