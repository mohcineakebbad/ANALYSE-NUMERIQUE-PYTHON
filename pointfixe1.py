import math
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
    raise RuntimeError("Convergence non atteinte") 
       
print(point_fixe(lambda x: (x+2/x)/2, 0.5, tol = 1e-8, nmax = 2))