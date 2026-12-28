"""Borne continue du raccourcissement. Uniquement des rationnels exacts."""
from fractions import Fraction as F
from math import factorial


def exiger(test):
    if not test:
        raise ValueError("Encadrement invalide")


def atan_inverse(n):
    # Les sommes se terminant par un terme négatif minorent arctan(1/n).
    bas = sum(F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(12))
    return bas, bas + F(1, 25*n**25)


def encadrer_pi():
    # tan(4 arctan(1/5)) = 120/119 et tan(4 arctan(1/5) - pi/4) = 1/239.
    a, b = atan_inverse(5)
    c, d = atan_inverse(239)
    p = F(3141592653589793, 10**15)
    q = p + F(1, 10**15)
    exiger(p < 16*a - 4*d < 16*b - 4*c < q)
    return p, q


P, Q = encadrer_pi()
H, K = P/14, Q/14  # H < h < K
ECHELLE = 10**15
COEFFICIENTS = tuple(F((-1)**i, factorial(2*i+1)) for i in range(10))


def sin2(x, haut):
    """Borne inférieure ou supérieure de sin²(x) sur le premier quadrant."""
    exiger(0 <= x <= P/2)
    # Les polynômes alternés aux degrés 19 et 17 encadrent le sinus.
    x2, p = x*x, 0
    for c in reversed(COEFFICIENTS[:9 if haut else 10]):
        p = p*x2 + c
    exiger(p >= 0)
    y = (p*x)**2
    # Réduire les dénominateurs en arrondissant vers l'extérieur.
    n = -((-y*ECHELLE)//1) if haut else (y*ECHELLE)//1
    return F(n, ECHELLE)


S0, S1 = sin2(H, False), sin2(K, True)
D0, D1 = S0*(1-S1), S1*(1-S0)
exiger(0 < D0 <= D1)


def facteur_a(x, haut):
    # sin²(h) - sin²(h - delta), delta = 0,30 h sin²(pi x).
    # Pour x = 1/2 la valeur de sin²(pi x) est exactement 1.
    if x == F(1, 2):
        z = F(1)
    else:
        z = sin2((Q if haut else P)*x, haut)
    angle = (H if haut else K) * (1 - F(3, 10)*z)
    return max(F(0), (S1 if haut else S0) - sin2(angle, not haut))


def facteur_b(x, haut):
    # cos²(hx) - sin²(h)
    return 1 - sin2((H if haut else K)*x, not haut) - (S0 if haut else S1)


def seuil(r):
    # Un raccourcissement r de la longueur retire 2r-r² de son carré.
    return 2*r-r*r


def certifier():
    # Côté près d'un bout de rail. Son rapport de longueur vaut au moins
    # cos(1,30 h) / cos(h).
    autre = (sin2(F(13, 10)*K, True)-S0)/(1-S1)
    exiger(autre < seuil(F(18, 1000)))

    # Côté près du centre. Sur [0, 1/2], A croît et B décroît.
    # Sur [1/2, 1], A(x) = A(1-x) et B(x) <= B(1-x).
    n = 2000
    temoin = F(497, 1000)
    bas = facteur_a(temoin, False)*facteur_b(temoin, False)/D1
    haut = max(facteur_a(F(i+1, n), True)*facteur_b(F(i, n), True)/D0
               for i in range(n//2))
    exiger(seuil(F(29229, 100000)) < bas <= haut < seuil(F(29231, 100000)))
    print("Maximum continu strictement entre 29,229 % et 29,231 %.")
    print("L'autre côté raccourcit de moins de 1,8 %.")


if __name__ == "__main__":
    certifier()
