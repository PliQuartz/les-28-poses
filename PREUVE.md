# Entre deux images, que devient la plaque ?

## Résultat

Une photographie de chacun des 28 passages au centre ou en bout de course laisse échapper un raccourcissement maximal de **29,23 %**, arrondi à deux décimales. Aux instants photographiés, même les vitesses sont exactes. Les 28 prises de vue déplacées à mi-chemin révèlent toutes le défaut.

Le dessin de référence et la figure mystère utilisent les mêmes droites, les mêmes extrêmes et les mêmes déphasages. Seule la manière de parcourir un rail change. Un témoin à vitesse constante permet de vérifier que les mesures détectent aussi une anomalie présente aux poses elles-mêmes.

| Mouvement | Écart maximal aux 28 poses | Aux 28 milieux | Sur les 5 600 instants | Plus grande différence simultanée entre deux côtés sur la grille |
|---|---:|---:|---:|---:|
| Référence | 0 % | 0 % | 0 % | 0 % |
| Uniforme | 35,8006 % | 35,3839 % | 35,8006 % | 44,6640 % |
| Mystère | 0 % | 29,2261 % | 29,2282 % | 29,2282 % |

Les écarts sont rapportés à la longueur de référence. Le tableau prend la valeur absolue. Dans la page, le signe indique si le côté le plus déformé s’est allongé ou raccourci. Les zéros du tableau sont exacts dans le modèle mathématique.

## 1 · Construire les sept glissières

Les positions sont dans le plan, axe vertical vers le haut. La demi-course vaut 1. Un tour correspond à un temps angulaire $t$ de 0 à $2\pi$. Posons $h=\pi/14$. Les sept points A à G portent les indices $k=0,\ldots,6$. La droite de chacun a pour angle $a_k=2kh$.

Pour dessiner un point, prendre sa position signée $f(t-a_k)$ sur sa droite. En notation complexe, le vecteur de direction $e^{i\,a}$ a pour coordonnées $(\cos a,\sin a)$. Le point vaut

$$
P_k(t)=e^{i\,a_k} f(t-a_k).
$$

Les côtés sont AB, BC, CD, DE, EF, FG et GA. La longueur de référence est $L=\sin(2h)$, soit environ 0,4338837391. L’écran affiche $100\,|P_{k+1}-P_k|/L$. Toutes les valeurs numériques sont calculées avant arrondi.

### Référence

Prendre $f(u)=\cos u$. La formule du cosinus donne

$$
P_k(t)=\frac12 e^{it}+\frac12 e^{i(2a_k-t)}.
$$

Le premier terme est un centre commun qui tourne dans un sens. Le second place les sept sommets à intervalles égaux sur un cercle de rayon 1/2 et tourne dans l’autre sens. Toute différence de deux points perd le premier terme. Sa longueur reste constante. Cela vaut pour les 21 distances, y compris les diagonales.

### Témoin uniforme

Prendre $f(u)=1-2u/\pi$ sur $[0,\pi]$, puis faire revenir le point à la même vitesse. La fonction est paire et de période $2\pi$. La vitesse change brutalement de sens aux extrémités. Cette loi ne sert pas au contrôle des vitesses de la figure mystère.

### Mystère

Sur le premier quart de tour, remplacer l’angle par un angle légèrement plus avancé, puis prendre le cosinus.

$$
\delta(u)=0{,}30\,h\sin^2(14u),\qquad
f(u)=\cos\bigl(u+\delta(u)\bigr),\quad 0\le u\le\pi/2.
$$

Prolonger par $f(\pi-u)=-f(u)$, puis par $f(-u)=f(u)$ et par périodicité de $2\pi$. Ce sont les mêmes règles pour les sept points. Sur le premier quart, la dérivée de l’angle est $1+0{,}30\pi\sin(28u)$. Elle est toujours au moins $1-0{,}30\pi>0$. Il n’y a donc aucun demi-tour supplémentaire sur un rail.

## 2 · Ce que prouvent les 28 contrôles

Pour chaque point, les passages au centre et aux extrémités ont lieu lorsque $t-a_k$ est un multiple de $\pi/2=7h$. Les extrémités donnent les 14 multiples pairs de $h$ dans un tour. Les passages au centre donnent les 14 multiples impairs. Les 28 instants sont distincts.

À $t=jh$, l’angle $u=t-a_k$ est lui-même un multiple de $h$ pour **chaque** curseur. Or $\delta(u)=0$ et $\delta'(u)=0$ à ces instants. La position et la vitesse du point sont donc exactement celles de la référence. Aux raccords de la loi par symétrie, les dérivées des deux côtés concordent aussi. Les accélérations ne sont pas soumises à cette égalité.

La page vérifie les sept positions aux 28 instants de la forme $(j+s)h$, avec $s$ compris entre 0 et 1. Elle compte une coïncidence lorsque le plus grand écart de position est au plus $10^{-10}$ demi-course. Le décalage affiché est $100s$ en pour cent. Le calcul de la vitesse est un contrôle complémentaire du protocole.

## 3 · Pourquoi cinq côtés restent exacts

Comme $14a_k$ est un multiple de $2\pi$, la valeur de $\delta(t-a_k)$ est commune à tous les points. Notons-la $\delta$. La symétrie utilisée au pliage du cosinus donne, entre les contrôles,

$$
P_k^{\rm mystère}(t)=P_k^{\rm référence}(t+\sigma_k\delta),
\qquad \sigma_k=\operatorname{sgn}(\sin(2(t-a_k))).
$$

Certains points se trouvent donc sur la plaque de référence un peu en avance, les autres un peu en retard. Deux voisins de même signe gardent exactement leur distance. Les sept angles $2(t-a_k)$ sont régulièrement espacés sur un cercle. Le signe du sinus change seulement aux deux extrémités d’un diamètre. Il y a précisément deux jonctions entre groupes, donc cinq côtés inchangés. On peut traiter la fermeture GA en prenant pour A l’angle $\pi$ au lieu de 0, car $f(u-\pi)=-f(u)$.

### Les deux côtés restants raccourcissent

Pour deux voisins, écrire leurs phases sous la forme $m+h$ et $m-h$. Si leurs corrections ont des signes opposés, les deux positions signées deviennent $\cos(m+h+b)$ et $\cos(m-h-b)$, avec $b=\delta$ ou $b=-\delta$. En développant le carré de la distance $D$ entre les positions sur les deux rails séparés de $2h$, on trouve

$$
D^2-L^2=4(\sin^2m-\sin^2h)\,
             \bigl(\sin^2(h+b)-\sin^2h\bigr).
$$

- À la jonction près d’une extrémité de rail, $m$ est à moins de $h$ d’un multiple de $\pi$ et $b=\delta$. Le premier facteur est négatif, le second positif.
- À la jonction près du centre, $m$ est à moins de $h$ de $\pi/2$ modulo $\pi$ et $b=-\delta$. Le premier facteur est positif, le second négatif.

Les deux côtés raccourcissent donc strictement entre les poses. La différence n’est pas un changement uniforme d’échelle.

## 4 · Une mesure à refaire à la main

Au milieu du premier intervalle, prendre $t=h/2$ et $\delta=0{,}30h$. Les coordonnées de D et E obtenues avec la loi mystère valent approximativement

| Point | x | y |
|---|---:|---:|
| D | 0,0591987673 | 0,2593667464 |
| E | 0,0099833640 | −0,0437399754 |

La distance vaut environ 0,3070762784. Sur la base 100, elle donne **70,773862**. Au même instant AB vaut 98,687153 et les cinq autres côtés valent 100. On peut refaire le calcul avec les colonnes `Dx`, `Dy`, `Ex` et `Ey` de la ligne `cam` au pas 100 dans [mesures.csv](mesures.csv).

## 5 · Encadrer le maximum continu

Le milieu est un bon témoin, sans être le sommet exact de la déformation. Dans le premier intervalle, le pas 99 sur 200 donne déjà 29,228249 %, légèrement plus que le pas 100. Une grille finie ne suffit pas pour certifier un maximum entre ses points.

Le petit raccourcissement, près de l’extrémité, est au plus $1-\cos(1{,}30h)/\cos h$, inférieur à 1,8 %. Cette borne se lit dans la formule de $D^2-L^2$ en prenant $\sin^2m=0$ et $b=0{,}30h$.

Pour le grand raccourcissement, prendre $x$ égal à la distance de $m$ au plus proche angle $\pi/2$ modulo $\pi$, divisée par $h$. Il parcourt $[0,1]$. Le décalage vaut $\delta=0{,}30h\sin^2(\pi x)$. Le carré de la longueur perd la fraction

$$
Z(x)=1-\frac{D^2}{L^2}
=\frac{A(x)B(x)}{\sin^2h\,(1-\sin^2h)},\qquad
A(x)=\sin^2h-\sin^2(h-\delta),\quad
B(x)=\cos^2(hx)-\sin^2h .
$$

Sur $[0,1/2]$, $A$ augmente et $B$ diminue. Sur la seconde moitié, $A(x)=A(1-x)$ et $B(x)\le B(1-x)$. Il suffit d’étudier la première moitié. Dans chaque intervalle $[a,b]$, le produit est majoré par $A(b)B(a)$. Le point $x=497/1000$ fournit à lui seul une borne inférieure du maximum.

[borne.py](borne.py) partage cette moitié en 1 000 intervalles de largeur 1/2 000. Tous les calculs utilisent des fractions. Les séries alternées de l’arctangente et du sinus servent à encadrer $\pi$ et les sinus. L’identité utilisée pour $\pi$ découle de $\tan(4\arctan(1/5))=120/119$ et de la formule de la tangente d’une différence. Les polynômes du sinus aux degrés 19 et 17 l’encadrent sur le premier quadrant. Chaque réduction de dénominateur arrondit vers l’extérieur.

Pour comparer un raccourcissement $r=1-D/L$ à un seuil, on compare $Z$ à $2r-r^2$. Le calcul établit **29,229 % < maximum continu < 29,231 %**. C’est cet encadrement qui justifie les deux décimales affichées pour le cas extrême.

## 6 · Contrôles et limites

[verifier.py](verifier.py) reconstruit les positions par rotations. La page HTML calcule directement la position signée de chaque curseur. Le contrôle facultatif `--interface` exécute le calcul embarqué avec Node.js et compare les coordonnées, les sept écarts de longueur et l’écart au tracé rigide pour les trois lois. Le compteur des 28 coïncidences est aussi vérifié aux 201 décalages accessibles par loi.

La grille comporte 5 600 instants par mouvement, soit 200 par intervalle. Le fichier de mesures retient les 28 poses et leurs 28 milieux. `pas` va de 0 à 5 599 dans le calcul complet. `pose_depart` est numérotée de 1 à 28. `fraction` est le décalage dans l’intervalle. Les coordonnées, longueurs et déplacements sont en demi-courses. `erreur_relative` et `etendue_relative` sont des fractions de $L$. Les trois codes `cos`, `lin`, `cam` correspondent à Référence, Uniforme et Mystère.

L’égalité des vitesses découle de la dérivation. Une différence centrée aux pas angulaires $10^{-5}$ et $5\times10^{-6}$, avec extrapolation linéaire vers zéro, vérifie numériquement les 196 valeurs aux poses. Le seuil de ce contrôle est $10^{-7}$.

Le contre-exemple porte sur ces instants choisis et cette loi de mouvement. Le décalage d’une demi-pose démasque cette construction précise. Il ne garantit rien pour un mouvement arbitraire. La lecture à l’écran dépend du rythme d’affichage de l’appareil. Les nombres sont calculés à l’instant choisi, indépendamment des images réellement affichées pendant la lecture.
