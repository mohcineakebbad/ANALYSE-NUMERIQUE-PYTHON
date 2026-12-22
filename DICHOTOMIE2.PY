import math
def dechotomie(f, a, b, tol = 10**-8):
    if f(a)*f(b)>0:
        raise ValueError("le racine n'existe pas dans cette intervalle")
    m=(a+b)/2
    fm = f(m)
    while abs(fm)>tol and abs((b-a)/2)>tol:
        m=(a+b)/2
        fm = f(m)
        print(a, b, fm)
        if f(a)*f(m)<0:
            b = m
        else:
            a = m
        m=(a+b)/2
        fm = f(m)
    return fm,m    
f = lambda x: x**3-x-2
print(dechotomie(f, 1, 2))
