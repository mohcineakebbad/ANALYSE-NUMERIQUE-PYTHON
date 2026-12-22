import math
def dichotomie(f, a, b, tol=1e-8, nmax=3):
    if f(a)*f(b) > 0:
        raise ValueError("le racine n'existe pas entre ")
    for k in range(1, nmax+1):
        m = (a+b)/2
        fm = f(m)
        print(m,fm,k,a,b)
        if (b-a)/2 < tol or abs(fm) < tol:
            return m,k
        elif f(a)*f(m)<0:
            b = m
        else:
            a = m
    return (a+b)/2
def point_fixe(g, x0, tol = 1e-8, nmax = 2):
    x =float(x0)
    for i in range(1, nmax+1):
     xn=g(x)
     print(i, x, xn,abs(xn- x))
     if not math.isfinite(xn):
        raise ValueError("Itere non fini")
     elif abs(xn-x)<tol:
        return xn,i
     x = xn # Passer a l’iteration suivante raise RuntimeError("Convergence non atteinte")
    return x,i 
f = lambda x: x**2-2
g = lambda x: (x+2/x)/2
print("dichotomie :", dichotomie(f, 1, 2))
print("point fixe :", point_fixe(g, 0.5))