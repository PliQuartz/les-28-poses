"""Le pari des deux pointes · exercice sur papier de PliQuartz.

Python 3.10+ et ReportLab 4.4.9. Aucun autre fichier source nécessaire.
Les coordonnées du dessin sont en mm depuis le coin supérieur gauche.
"""
from math import cos, sin, pi, remainder, atan2
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase.pdfdoc import PDFDictionary, PDFInfo, PDFString
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas

H = pi / 14
COTE = 60
ECHELLE = COTE / sin(2 * H)
ORIGINE = complex(105, 192)
CADRE = (14, 51, 196, 201)
SANS, GRAS, TITRE = "Helvetica", "Helvetica-Bold", "Times-Bold"
NOIR, ENCRE, SECONDAIRE = 0.04, 0.10, 0.30


def position(k, fraction):
    """Loi Mystère repliée dans un quart de tour, puis repère de la photo."""
    t = (9 + fraction) * H
    a = 2 * k * H
    u = abs(remainder(t - a, 2 * pi))
    v = min(u, pi - u)
    d = 0.30 * H * sin(14 * v) ** 2
    s = cos(v + d) if u <= pi / 2 else -cos(v + d)
    # Même cadrage pour les deux vues. Rotation horaire de pi/7, y vers le bas.
    direction = complex(cos(2 * H - a), sin(2 * H - a))
    return ORIGINE + ECHELLE * s * direction, direction


class Notice(PDFInfo):
    """Supprime les dates artificielles d’un PDF reproductible."""
    title = "Le pari des deux pointes"
    author = "PliQuartz"
    subject = "Les 28 poses. Atelier de géométrie sur deux feuilles A4."

    def format(self, document):
        champs = {"Title": self.title, "Author": self.author, "Subject": self.subject,
                  "Producer": "ReportLab"}
        return PDFDictionary({k: PDFString(v) for k, v in champs.items()}).format(document)


def xy(z):
    return z.real * mm, (297 - z.imag) * mm


class Feuille:
    def __init__(self, pdf):
        self.c = pdf

    def ligne(self, a, b, ep=0.32, gris=NOIR, rythme=(), rond=False):
        c = self.c
        c.setLineWidth(ep * mm)
        c.setStrokeGray(gris)
        c.setLineCap(1 if rond else 0)
        c.setDash([k * mm for k in rythme])
        c.line(*xy(a), *xy(b))
        c.setDash([])

    def trait(self, x, y, xx, yy, *args, **kwargs):
        self.ligne(complex(x, y), complex(xx, yy), *args, **kwargs)

    def polygone(self, pts, fond=None, bord=None, ep=0.32):
        c = self.c
        p = c.beginPath()
        p.moveTo(*xy(pts[0]))
        for z in pts[1:]:
            p.lineTo(*xy(z))
        p.close()
        if fond is not None:
            c.setFillGray(fond)
        if bord is not None:
            c.setLineWidth(ep * mm)
            c.setStrokeGray(bord)
        c.setLineJoin(1)
        c.drawPath(p, fill=int(fond is not None), stroke=int(bord is not None))

    def disque(self, z, r, fond, bord=None, ep=0.32):
        c = self.c
        c.setFillGray(fond)
        if bord is not None:
            c.setStrokeGray(bord)
            c.setLineWidth(ep * mm)
        c.circle(*xy(z), r * mm, stroke=int(bord is not None), fill=1)

    def texte(self, x, y, s, corps=12, police=SANS, gris=ENCRE, align="g", maxi=None,
              espace=0):
        s.encode("cp1252")
        largeur = (stringWidth(s, police, corps) + espace * (len(s) - 1)) / mm
        if maxi is not None and largeur > maxi:
            raise ValueError(f"Texte trop long de {largeur-maxi:.1f} mm · {s}")
        x -= {"g": 0, "c": 0.5, "d": 1}[align] * largeur
        if x < 9 or x + largeur > 201 or y < 9 or y > 287:
            raise ValueError(f"Texte hors zone · {s}")
        c = self.c
        t = c.beginText(x * mm, (297 - y) * mm)
        t.setFillGray(gris)
        t.setFont(police, corps)
        t.setCharSpace(espace)
        t.textOut(s)
        t.setCharSpace(0)
        c.drawText(t)

    def coin(self, x, y, dx, dy):
        self.trait(x, y, x + 4 * dx, y, 0.36, 0.38)
        self.trait(x, y, x, y + 4 * dy, 0.36, 0.38)

    def case(self, x, y):
        z = complex(x, y)
        self.polygone([z, z+4.1, z+4.1+4.1j, z+4.1j], 1, ENCRE, 0.38)

    def entete(self, n):
        # Signature et repère temporel. Seule la pastille pleine change.
        for sign in (-1,1):
            self.ligne(18+13.3j, complex(18+sign*3.5, 10.7), 0.6)
            self.disque(complex(18+sign*3.5, 10.7), 0.72, 1, NOIR, 0.4)
        self.disque(18+13.3j, 1.05, NOIR)
        self.texte(25, 13.6, "PliQuartz", 12, GRAS)
        self.trait(48, 10, 48, 14, 0.28, 0.55)
        self.texte(52, 13.4, "LES 28 POSES", 10, GRAS, SECONDAIRE, espace=1.12)
        self.texte(94, 13.4, "A4   /   RECTO   /   100 %", 10, SANS, SECONDAIRE, espace=0.36)
        self.texte(196, 13.4, ["01   /   PRÉDIRE","02   /   VÉRIFIER"][n], 10, GRAS,
                   NOIR, "d", espace=1.04)
        self.trait(14, 17.6, 196, 17.6, 0.42)
        self.texte(14, 31.2, ["Le pari des deux pointes", "La photo intermédiaire"][n],
                   31, TITRE, NOIR, maxi=129)
        self.trait(151, 25.2, 191, 25.2, 0.34, 0.25)
        for i, legende in enumerate(("10", "milieu", "11")):
            x = 151 + 20*i
            self.disque(complex(x, 25.2), 1.9 if i == n else 1.2,
                        NOIR if i == n else 1, NOIR, 0.39)
            self.texte(x, 31.7, legende, 10.5, GRAS if i == n else SANS,
                       NOIR if i == n else SECONDAIRE, "c")
        phrases = [
            ("Découpez la bande du bas. Posez la pointe du triangle noir au centre de B.",
             "Alignez le bord sur BA, puis pivotez autour de B jusqu’à BC. Retirez la bande pour voter."),
            ("L’échelle reste la même. Reposez la pointe du triangle noir au nouveau centre de B.",
             "Alignez le bord sur BA, puis sur BC. Observez les pointes et retirez la bande pour répondre.")
        ][n]
        for i, phrase in enumerate(phrases):
            self.texte(14, 39.5 + i*5.9, phrase, 12, maxi=182)

    def cadre(self):
        x, y, xx, yy = CADRE
        for a, i in ((x, 1), (xx, -1)):
            for b, j in ((y, 1), (yy, -1)):
                self.coin(a, b, i, j)
        self.trait(21, 57.3, 31, 57.3, 0.42, 0.37, (1.2, 0.92))
        self.texte(33.5, 58.4, "Rail", 10, SANS, SECONDAIRE)
        self.trait(21, 62.9, 31, 62.9, 1.02)
        self.texte(33.5, 64, "À mesurer", 10, GRAS)
        self.trait(159, 58, 189, 58, 0.41)
        for x in (159, 189):
            self.trait(x, 56.6, x, 59.4, 0.41)
        self.texte(174, 64, "30 mm", 10, SANS, SECONDAIRE, "c")

    def point(self, z, lettre, offset):
        mesure = lettre in "ABC"
        if mesure:
            self.disque(z, 4.1, 1, NOIR, 0.62)
            if lettre == "B":
                self.disque(z, 3.0, 1, NOIR, 0.36)
            for k in (1, -1, 1j, -1j):
                self.ligne(z+1.45*k, z+3.86*k, 0.32, NOIR)
            self.disque(z, 0.76, NOIR)
        else:
            self.disque(z, 2.12, 1, 0.20, 0.44)
            self.disque(z, 0.61, ENCRE)
        pos = z+offset
        self.texte(pos.real, pos.imag+(2 if mesure else 1.48), lettre,
                   16 if mesure else 12, GRAS, NOIR if mesure else SECONDAIRE, "c")

    def figure(self, n):
        donnees = [position(k, n/2) for k in range(7)]
        pts = [p for p, _ in donnees]
        self.cadre()
        self.polygone(pts, 0.953)
        # Mêmes portions de rails dans les deux photos, dans la course du modèle.
        bornes = [(-97,-60), (-48,48), (36,97)] + [(27,ECHELLE)]*4
        for (_,u), (debut,fin) in zip(donnees,bornes):
            self.ligne(ORIGINE+debut*u, ORIGINE+fin*u, 0.30, 0.50, (1.55, 1.22))
        for k, a in enumerate(pts):
            self.ligne(a, pts[(k+1)%7], 1.16 if k<2 else 0.5,
                       NOIR if k<2 else 0.33, rond=True)
        # Le petit arc indique le geste du gabarit. Son rayon ne sert pas à mesurer.
        a,b,c=pts[:3]
        t0, t1 = [atan2((p-b).imag,(p-b).real) for p in (a,c)]
        t0 += 0.18
        t1 -= 0.18
        arc=[b+20*complex(cos(t),sin(t)) for t in
             [t0+(t1-t0)*i/40 for i in range(41)]]
        for u,v in zip(arc,arc[1:]):
            self.ligne(u,v,0.43,0.18,rond=True)
        for tip, inner in ((arc[0],arc[1]), (arc[-1],arc[-2])):
            v = (inner-tip) / abs(inner-tip)
            self.polygone([tip,tip+v*(3.4+1.28j),tip+v*(3.4-1.28j)],0.18)
        decalages = [7-8.6j, -9.1j, -7-8.6j, 8.6-1j, 9-2j, -9-2j, -8.6-1j]
        for z, nom, off in zip(pts, "ABCDEFG", decalages):
            self.point(z,nom,off)

    def bande(self):
        self.trait(10, 272, 200, 272, 0.31, 0.24, (2.4, 1.2))
        for x in (33,177):
            self.trait(x, 272, x, 288, 0.31, 0.24, (2.4,1.2))
        for x,lettre in zip((45,105,165), "ABC"):
            z=complex(x,272)
            self.polygone([z,z-3.1+5.2j,z+3.1+5.2j],NOIR if lettre=="B" else 1,NOIR,0.48)
            self.texte(x,284.4,lettre,15,GRAS,NOIR,"c")
        for x in (75,135):
            self.trait(x-20,281.8,x-10,281.8,0.32,0.35)
            self.trait(x+10,281.8,x+20,281.8,0.32,0.35)
            self.texte(x,283.2,"60 mm",11,GRAS,ENCRE,"c")

    def prediction(self):
        self.texte(14, 211, "Pose 10. Les deux pointes tombent juste.", 19, TITRE)
        self.texte(14, 218, "Sept points glissent sur des rails droits. On prend 28 photos par tour, à intervalles égaux.", 12, maxi=182)
        self.texte(14, 224, "Sur chaque photo, les sept côtés mesurent 60 mm. On ajoute maintenant un cliché.", 12, maxi=182)
        self.trait(14, 230, 196, 230, 0.3, 0.55)
        self.texte(14, 239, "Au milieu de l’intervalle entre les poses 10 et 11, quelles pointes viseront juste ?",
                   13, GRAS, maxi=182)
        for x, mot in zip((14,65,111,157),("Les deux", "A seule", "C seule", "Aucune")):
            self.case(x,244.7)
            self.texte(x+7,248.6,mot,12,GRAS)
        self.texte(14, 257, "Gardez la feuille 2 cachée jusqu’au vote, avec son volet de réponse replié au dos.",
                   11.5, SANS, SECONDAIRE, maxi=182)
        self.texte(105, 268.2, "Coupez le long des trois traits interrompus, jusqu’aux bords de la feuille.",
                   10.4, SANS, SECONDAIRE, "c", maxi=182)
        self.bande()

    def revelation(self):
        self.texte(14,210.8, "Où arrive chaque pointe ?", 19, TITRE)
        self.texte(14,217.9, "Ce cliché a été pris au milieu de l’intervalle de temps entre les poses 10 et 11.", 12, maxi=182)
        for x,s in zip((70,120,170),("Avant le centre", "Sur le centre", "Après le centre")):
            self.texte(x,226.2,s,11,GRAS,NOIR,"c")
        self.trait(14,228.8,196,228.8,0.25,0.52)
        for y,nom in ((235.7, "Pointe A"),(243.6, "Pointe C")):
            self.texte(14, y, nom, 12, GRAS)
            for x in (70,120,170):
                self.case(x-2.05, y-3.6)
        for x,xx in ((14,71),(139,196)):
            self.trait(x,252,xx,252,0.35,0.3,(6,1.5,1.2,1.5))
        self.texte(105,250.4,"Dépliez après la mesure",10.5,GRAS,SECONDAIRE,"c")
        self.texte(14,262.6,"A tombe juste. La pointe C dépasse de 17,54 mm.",
                   20,TITRE,NOIR,maxi=182)
        self.texte(14,270.3,"AB sert de témoin et garde ses 60 mm. BC ne mesure plus que 42,46 mm.",12,maxi=182)
        self.texte(14,276.5,"Il a raccourci de 29,23 %. À la pose 11, les sept côtés mesurent à nouveau 60 mm.",12,maxi=182)
        self.texte(14,285.2,"Une déformation a échappé aux 28 photos.",13,GRAS,maxi=182)

    def page(self, n):
        self.entete(n)
        self.figure(n)
        self.prediction() if n == 0 else self.revelation()
        self.c.showPage()


def construire(sortie):
    c=Canvas(sortie,pagesize=A4,invariant=True,pageCompression=False,
             pdfVersion=(1,7),lang="fr-FR")
    c._doc.info=Notice()
    c._doc.Catalog.setPageLayout("SinglePage")
    c._doc.Catalog.setPageMode("UseNone")
    c.setViewerPreference("PrintScaling", "None")
    feuille=Feuille(c)
    for n in (0,1):
        feuille.page(n)
    c.save()


def main():
    import argparse
    from io import BytesIO

    p = argparse.ArgumentParser(description="Dessiner les deux feuilles A4 sur un nouveau fichier.")
    p.add_argument("sortie", type=Path, help="Nom libre avec l’extension .pdf")
    sortie = p.parse_args().sortie
    if sortie.suffix.lower() != ".pdf":
        p.error("Choisissez un nom qui se termine par .pdf")
    fichier = BytesIO()
    construire(fichier)
    try:
        with sortie.open("xb") as flux:
            flux.write(fichier.getvalue())
    except FileExistsError:
        p.error("Fichier déjà présent. Choisissez un nouveau nom.")
    except OSError:
        p.error("Écriture impossible. Vérifiez le dossier de destination.")


if __name__ == "__main__":
    main()
