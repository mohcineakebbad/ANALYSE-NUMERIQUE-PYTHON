def lineaire(x0, y0, x1, y1, x):
    # TODO 1 : verifier que les abscisses sont differentes
    if x0 == x1:
        raise ValueError("Les abscisses doivent etre differentes")

    # TODO 2 : calculer la pente
    a = (y1 - y0) / (x1 - x0)

    # TODO 3 : calculer et retourner P(x)
    return y0 + a * (x - x0)


def par_morceaux(xs, ys, x):
    # TODO 4 : verifier la longueur des listes
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("Listes invalides")

    # Verifier que les abscisses sont strictement croissantes
    for i in range(len(xs) - 1):
        if xs[i] >= xs[i + 1]:
            raise ValueError("Les abscisses doivent etre croissantes")

    # Verifier que x appartient au domaine
    if x < xs[0] or x > xs[-1]:
        raise ValueError("x est en dehors du domaine")

    # TODO 5 : trouver le bon intervalle
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            # TODO 6 : appeler la fonction lineaire
            return lineaire(
                xs[i], ys[i],
                xs[i + 1], ys[i + 1],
                x
            )
# Donnees de l'activite 4
xs = [0, 1, 2, 4]
ys = [1, 3, 2, 6]
# TODO 7 : tester les valeurs demandees
for x in [0.5, 1.5, 3]:
    resultat = par_morceaux(xs, ys, x)
    print(f"P({x}) = {resultat}")

for x, y in zip(xs, ys):
    resultat = par_morceaux(xs, ys, x)
    print(f"x = {x}, valeur = {resultat}, exacte = {y}")
import numpy as np
import matplotlib.pyplot as plt
xs = [0, 1, 2, 4]
ys = [1, 3, 2, 6]
# Creer les points pour le graphique
x_graph = np.linspace(xs[0], xs[-1], 200)
# Calculer les valeurs interpolees
y_graph = [
    par_morceaux(xs, ys, x)
    for x in x_graph
]

# Tracer la courbe interpolante
plt.plot(
    x_graph,
    y_graph,
    label="Interpolation lineaire par morceaux"
)

# Tracer les points experimentaux
plt.scatter(
    xs,
    ys,
    color="red",
    label="Points experimentaux",
    zorder=3
)

plt.xlabel("x")
plt.ylabel("P(x)")
plt.title("Interpolation lineaire par morceaux")
plt.grid(True)
plt.legend()
plt.show()



import numpy as np
import matplotlib.pyplot as plt
def f(x):
    return x**2

x_test = np.linspace(0, 2, 1001)
for n in [2, 3, 5, 10, 20]:
    # Generer les n noeuds
    xs = np.linspace(0, 2, n)
    ys = f(xs)
    # Interpolation par morceaux
    y_interp = [
        par_morceaux(
            xs.tolist(),
            ys.tolist(),
            x
        )
        for x in x_test
    ]

    # Calcul de l'erreur maximale
    erreur = np.max(
        np.abs(f(x_test) - np.array(y_interp))
    )

    print(
        f"Nombre de noeuds : {n}, "
        f"Erreur maximale : {erreur:.6f}"
    )
