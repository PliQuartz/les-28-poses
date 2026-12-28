"""Les 28 poses. Contrôle numérique sans dépendance externe (Python 3.10+)."""
import argparse
import csv
import itertools
import math
from cmath import rect
from pathlib import Path

ICI = Path(__file__).resolve().parent
N, PAS, TOTAL = 7, 200, 5600
H = math.pi / 14
L = math.sin(2 * H)
SEUIL = 1e-10
LOIS = ("cos", "lin", "cam")
NOMS = "ABCDEFG"
ARETES = tuple(NOMS[i] + NOMS[(i+1) % N] for i in range(N))
ENTETE = ["loi", "pas", "pose_depart", "fraction", "angle_rad"]
ENTETE += [c + dim for c in NOMS for dim in ("x", "y")]
ENTETE += list(ARETES) + ["deplacement_max", "erreur_relative", "etendue_relative"]


def exiger(test, message):
    if not test:
        raise ValueError(message)


def reference(k, t):
    # Centre et sommet tournent en sens opposés.
    return rect(0.5, t) + rect(0.5, 4*k*H-t)


def reconstruire(k, t, loi):
    """Construction indépendante par deux rotations au lieu de la loi repliée du dessin."""
    u = t - 2*k*H
    if loi == "lin":
        course = 1 - 2 * abs(math.remainder(u, 2*math.pi)) / math.pi
        return rect(course, 2*k*H)
    if loi == "cam":
        delta = 0.30*H*math.sin(14*t)**2
        t += math.copysign(delta, math.sin(2*u))
    return reference(k, t)


def releve(loi, i):
    t = H * i / PAS
    points = [reconstruire(k, t, loi) for k in range(N)]
    longueurs = [abs(points[k] - points[(k+1) % N]) for k in range(N)]
    translation = max(abs(z-reference(k, t)) for k, z in enumerate(points))
    erreur = max(abs(d/L-1) for d in longueurs)
    etendue = (max(longueurs)-min(longueurs)) / L
    return points, longueurs, (translation, erreur, etendue)


def ligne(loi, i, points, longueurs, stats):
    mesures = [i % PAS / PAS, H*i/PAS]
    mesures.extend(v for z in points for v in (z.real, z.imag))
    mesures.extend(longueurs)
    mesures.extend(stats)
    return [loi, str(i), str(1+i//PAS)] + [format(0 if abs(x) < 1e-14 else x, ".12f") for x in mesures]


def archives(lignes, ecrire):
    fichier = ICI / "mesures.csv"
    if ecrire:
        with fichier.open("w", newline="", encoding="utf8") as f:
            csv.writer(f, lineterminator="\n").writerows([ENTETE] + lignes)
    with fichier.open(encoding="utf8", newline="") as f:
        table = csv.reader(f)
        exiger(next(table) == ENTETE, "En-tête inattendu")
        for n, (a, b) in enumerate(itertools.zip_longest(table, lignes), 2):
            exiger(a is not None and b is not None and len(a) == len(b), f"Ligne absente {n}")
            exiger(a[:3] == b[:3] and all(abs(float(x)-float(y)) < SEUIL
                   for x, y in zip(a[3:], b[3:])), f"Écart dans mesures.csv à la ligne {n}")
    print(f"{len(lignes)} lignes du fichier de mesures vérifiées.")


def vitesse():
    # Contrôle supplémentaire, indépendant de la preuve par dérivation.
    maxi = 0.0
    for j, k in itertools.product(range(28), range(N)):
        t = H*j

        def pente(dt):
            return (reconstruire(k, t+dt, "cam")-reconstruire(k, t-dt, "cam")) / (2*dt)

        observee = 2*pente(5e-6)-pente(1e-5)
        attendue = rect(-math.sin(t-2*k*H), 2*k*H)
        maxi = max(maxi, abs(observee-attendue))
    exiger(maxi < 1e-7, "Vitesses différentes aux poses")
    print(f"196 vitesses aux poses, écart numérique maximal {maxi:.3g}.")


def interface():
    """Option locale. Lire et évaluer le seul calcul du fichier livré avec Node.js."""
    import json
    import subprocess
    import re
    html = (ICI / "index.html").read_text(encoding="utf8")
    source, = re.findall(r'<script id="geometrie">(.*?)</script>', html, re.S)
    # Aucun DOM ni module du projet n'est requis pour ce calcul.
    pilote = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const moteur = vm.runInNewContext(fs.readFileSync(0,'utf8')+'\nplaque',{}, {timeout:2000});
for (const mode of ['cos','lin','cam']) {
  for (let i=0; i<5600; i++) {
    const m=moteur.mesurer(i*moteur.H/200, mode);
    process.stdout.write(JSON.stringify([mode,i,...m.p.flat(),...m.ecarts,m.delta])+'\n');
  }
  for (let s=0;s<=200;s++){
    const cible=mode==='cos'||(mode==='cam'&&(s===0||s===200))?28:0;
    if(moteur.conformes(s/200,mode)!==cible) throw Error('Contrôles décalés');
  }
}
"""
    resultat = subprocess.run(["node", "-e", pilote], input=source, text=True,
                              encoding="utf8", stdout=subprocess.PIPE, check=True, timeout=45)
    maximum = 0.0
    total = 0
    for total, brut in enumerate(resultat.stdout.splitlines(), 1):
        loi, i, *lus = json.loads(brut)
        exiger((loi, i) == (LOIS[(total-1)//TOTAL], (total-1) % TOTAL), "Ordre des poses")
        p, d, stats = releve(loi, i)
        valeurs = [v for z in p for v in (z.real, z.imag)] + [x/L-1 for x in d] + [stats[0]]
        exiger(len(valeurs) == len(lus), "Dimensions de l'interface")
        ecart = max(abs(x-y) for x, y in zip(lus, valeurs))
        exiger(ecart < SEUIL, f"Écart dans l'interface, {loi}, pas {i}")
        maximum = max(maximum, ecart)
    exiger(total == 3*TOTAL, "Calcul incomplet dans le navigateur")
    print(f"Calcul embarqué, {total} instants comparés, écart maximal {maximum:.3g}.")
    print("Compteur des 28 images vérifié pour les 603 combinaisons de décalage et de loi.")


def main(ecrire, comparer):
    lignes = []
    orig = [reference(k, 0) for k in range(N)]
    pire_distance = 0
    for loi in LOIS:
        controle = milieu = grille = largeur = positions = 0.0
        for i in range(TOTAL):
            p, d, stats = releve(loi, i)
            deplacement, erreur, etendue = stats
            if i % PAS in (0, PAS//2):
                lignes.append(ligne(loi, i, p, d, stats))
            if i % PAS == 0:
                controle = max(controle, erreur)
                positions = max(positions, deplacement)
            if i % PAS == PAS//2:
                milieu = max(milieu, erreur)
            grille = max(grille, erreur)
            largeur = max(largeur, etendue)
            if loi == "cos":
                for a, b in itertools.combinations(range(N), 2):
                    pire_distance = max(pire_distance, abs(abs(p[a]-p[b])-abs(orig[a]-orig[b])))
            if loi == "cam" and i % PAS:
                exiger(sum(x < L-SEUIL for x in d) == 2 and max(d) <= L+SEUIL,
                       f"Nombre de côtés raccourcis au pas {i}")
                if i % PAS == 100:
                    exiger(abs(erreur - 0.29226138094017) < SEUIL, "Milieu différent")
        print(f"{loi} | erreur maximale aux poses {controle:.6%}, "
              f"aux milieux {milieu:.6%}, sur la grille {grille:.6%}, étendue {largeur:.6%}")
        if loi == "cos":
            exiger(pire_distance < SEUIL, "Perte de rigidité de la référence")
            print(f"Écart sur les 21 distances de référence, au plus {pire_distance:.3g}.")
        elif loi == "lin":
            exiger(controle > 0.10, "Prévision réfutée sur le témoin")
        else:
            exiger(positions < SEUIL and grille > 0.12 and largeur > 0.12, "Prévision réfutée")
            print(f"Écart de position maximal aux poses {positions:.3g}.")
    exiger(1-0.30*math.pi > 0, "La phase peut revenir en arrière")
    archives(lignes, ecrire)
    vitesse()
    if comparer:
        interface()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="régénère uniquement mesures.csv")
    parser.add_argument("--interface", action="store_true", help="compare aussi le calcul HTML avec Node.js")
    args = parser.parse_args()
    main(args.ecrire, args.interface)
