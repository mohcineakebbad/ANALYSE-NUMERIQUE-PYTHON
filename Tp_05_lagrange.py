import math
import matplotlib.pyplot as plt
# ---------- Partie 10 : algorithme ----------
def verifier_noeuds(X):
    if len(X) == 0:
        raise ValueError("La liste des nœuds est vide.")
    if len(set(X)) != len(X):
        raise ValueError("Les nœuds doivent être distincts.")
def base_lagrange(X, i, x):
    """Valeur de la base L_i au point x."""
    verifier_noeuds(X)
    produit = 1.0
    for j in range(len(X)):
        if j != i: 
            produit *= (x - X[j]) / (X[i] - X[j])
    return produit
def lagrange(X, Y, x):
    if len(X) != len(Y):
        raise ValueError("X et Y doivent avoir la même longueur.")
    verifier_noeuds(X)
    somme = 0.0
    for i in range(len(X)):
        somme += Y[i] * base_lagrange(X, i, x)
    return somme
def grille(a, b, N):
    """N points régulièrement espacés de [a, b]."""
    points = []
    for k in range(N):
        points.append(a + k * (b - a) / (N - 1))
    return points
# ---------- Partie 11 : tests ----------
def tests():
    tol = 1e-9
    X, Y = [0, 1, 2], [1, 3, 2]
    print("P(1.5) =", lagrange(X, Y, 1.5), "(calcul manuel : 2.875)")
    assert abs(lagrange(X, Y, 1.5) - 2.875) < tol
    for xi, yi in zip(X, Y):
        assert abs(lagrange(X, Y, xi) - yi) < tol
    for f in (lambda t: 5, lambda t: 2 * t**2 - 3 * t + 1):
        valeurs = [f(t) for t in X]
        for t in (-1, 0.3, 1.5, 3):
            assert abs(lagrange(X, valeurs, t) - f(t)) < tol
    try:
        lagrange([0, 1, 1], [1, 2, 3], 0.5)
    except ValueError as e:
        print("Nœuds identiques refusés :", e)
    else:
        raise AssertionError("Les nœuds identiques auraient dû être refusés.")
    print("Tous les tests sont réussis.")
def etude_exponentielle():
    X = [0, 0.5, 1]
    Y = [math.exp(t) for t in X]
    T = grille(0, 1, 101)
    F = [math.exp(t) for t in T]
    P = [lagrange(X, Y, t) for t in T]
    E = [abs(f - p) for f, p in zip(F, P)]
    W = [abs((t - X[0]) * (t - X[1]) * (t - X[2])) for t in T]
    borne = math.e / 6 * max(W)
    print(f"exp : erreur max échantillonnée = {max(E):.6f}, borne = {borne:.6f}")
    plt.figure(figsize=(8, 5))
    plt.plot(T, F, label="f(x) = exp(x)")
    plt.plot(T, P, "--", label="P2(x)")
    plt.plot(X, Y, "ko", label="nœuds")
    plt.title("Interpolation de exp sur [0, 1]")
    plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.grid(True)
    plt.savefig("exp_interpolation.png", dpi=150); plt.close()
    plt.figure(figsize=(8, 5))
    plt.plot(T, E, label="|f - P2|")
    plt.title("Erreur absolue")
    plt.xlabel("x"); plt.ylabel("erreur"); plt.legend(); plt.grid(True)
    plt.savefig("exp_erreur.png", dpi=150); plt.close()
# ---------- Partie 12 : phénomène de Runge ----------
def runge():
    f = lambda t: 1 / (1 + 25 * t**2)
    T = grille(-1, 1, 401)
    F = [f(t) for t in T]
    plt.figure(figsize=(9, 6))
    plt.plot(T, F, "k", linewidth=2, label="f(x)")
    for n in (4, 8, 12):
        X = grille(-1, 1, n + 1)
        Y = [f(t) for t in X]
        P = [lagrange(X, Y, t) for t in T]
        erreur = max(abs(a - b) for a, b in zip(F, P))
        print(f"Runge n={n:2d} : erreur max échantillonnée = {erreur:.4f}")
        plt.plot(T, P, label=f"n = {n}")
    plt.title("Phénomène de Runge (nœuds équidistants)")
    plt.xlabel("x"); plt.ylabel("y"); plt.legend(); plt.grid(True)
    plt.savefig("runge.png", dpi=150); plt.close()
if __name__ == "__main__":
    tests()
    etude_exponentielle()
    runge()