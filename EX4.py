import math
def point_fixe(g, x0, tol = 1e-8, nmax = 10):
    x = float(x0)
    for k in range(1, nmax+1):
       xn = g(x)
       print(k, xn, abs(xn-x))
       if not math.isfinite(xn):
             raise ValueError("iteration infini")
       if abs(xn-x)<tol:
              return xn, k
       x = xn
    return x, nmax
g1 = lambda x : (x+2/x)/2
print("g1(x) = ", point_fixe(g1, 1.5))
g2 = lambda x : 2/x
print("g2(x) = ", point_fixe(g2, 1.5))
dg1 = lambda x : 1/2-1/x**2
dg2 = lambda x : -2/x**2
print("|g1(x)| = ", abs(dg1(math.sqrt(2))))
print("|g2(x)| = ", abs(dg2(math.sqrt(2))))