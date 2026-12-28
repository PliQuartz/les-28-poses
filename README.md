# Les 28 poses

Sept points glissent sur sept rails. Chaque fois que l’un d’eux passe au centre ou en bout de course, on prend une photo. Sur les 28 images d’un tour, le polygone coïncide avec une plaque rigide. **Que se passe-t-il entre deux photos ?**

[**Tenter le pari**](https://pliquartz.github.io/les-28-poses/#pose-10) · [**Try in English**](https://pliquartz.github.io/les-28-poses/#en-10) · [Deux feuilles A4](le-pari-des-deux-pointes.pdf) · [Télécharger le ZIP](https://github.com/PliQuartz/les-28-poses/releases/download/v1.0.1/les-28-poses-1.0.1.zip)

**Retour à la page · 1.0.1.** Le temps, les sept longueurs et le verdict se recalent ensemble. Le navigateur peut retenir la paire de photos, le temps, le mouvement et la visibilité de la plaque dans l’entrée d’historique courante. Le lien partagé ouvre toujours la question de départ.

**Returning to the page · 1.0.1.** Time, all seven lengths and the verdict now agree. Your browser may keep the frame pair, time offset, motion and template visibility in the current history entry. A shared link still opens the initial question.

## Le pari des deux pointes

Sur la photo 10, A et C sont tous les deux à 60 mm de B. La bande de papier porte trois pointes. Celle du milieu, B, sert de pivot. Les pointes A et C sont chacune à 60 mm de B. **À la moitié du temps entre les photos 10 et 11**, quelles pointes viseront encore juste ?

Votez avant de regarder. **Les deux, A seule, C seule ou aucune ?**

![Sur la photo 10, BA et BC valent 100 à l’écran. Sur le papier, placez la pointe noire centrale sur B. Les deux pointes extérieures sont chacune à 60 mm du pivot.](le-pivot.png)

- **Écran.** [Ouvrir la pose 10](https://pliquartz.github.io/les-28-poses/#pose-10). Gardez **Mystère** à **0 %**. Après le vote, choisissez **Voir à mi-chemin**. Comparez AB et BC à **100**, l’équivalent de 60 mm. Le pourcentage près du curseur indique le temps écoulé.
- **Papier.** [Imprimer les deux A4](le-pari-des-deux-pointes.pdf) à 100 %, recto seul. Vérifiez les repères de 30 mm et découpez la bande. Sur la première feuille, posez la pointe noire sur B. Alignez le bord sur BA, puis pivotez vers BC. Après le vote, sortez la seconde, réponse repliée au dos. Recommencez depuis le **nouveau centre B**.

<details>
<summary>Ouvrir la réponse et relever un deuxième défi</summary>

**A seule.** À mi-temps, AB vaut 100 et BC vaut 70,77. Sur le dessin, la pointe marquée C dépasse sa cible de 17,54 mm. À la pose 11, tous les côtés retrouvent leur longueur. Pour le voir, choisissez **Revenir à la pose** puis la flèche de droite. Les flèches gardent le décalage du curseur.

**Deux longueurs suffisent-elles ?** [Ouvrir la pose 12](https://pliquartz.github.io/les-28-poses/#pose-12) et placer le curseur à 25 %. Les deux pointes visent juste, mais CD vaut 85,67 et FG 99,23. Comparez avec **Référence** puis **Uniforme**, sans déplacer le curseur.

Les 28 photos du mouvement mystère partagent avec la plaque rigide les positions et même les vitesses instantanées des sept points. Entre les photos, un groupe prend de l’avance et l’autre du retard. Seuls les deux côtés qui joignent ces groupes raccourcissent.

</details>

## The two-tip challenge

Seven points slide along straight tracks. Every time a point reaches the centre or an end, a camera fires. All 28 frames in a loop match a rigid plate. What happens between frames?

In frame 10, A and C are both 60 mm from B. The paper strip has three pointers. B marks the pivot in the middle. A and C are each 60 mm from B. **Halfway in time between frames 10 and 11, which outer pointers will still hit their targets?** Vote first. Both, A only, C only or neither?

- **Screen.** [Open frame 10](https://pliquartz.github.io/les-28-poses/#en-10). Keep **Mystery** paused at **0%**. Select **See halfway** after the vote. Compare AB and BC with **100**, the equivalent of 60 mm.
- **Paper.** Print the [two A4 sheets](le-pari-des-deux-pointes.pdf) in French at 100%, single-sided. Check both 30 mm marks and cut out the strip. Hold the central black tip at B, align the edge with BA, then pivot towards BC. After voting, reveal the second sheet with the answer folded back. Repeat from the **new B**.

<details>
<summary>Check the answer and try another frame</summary>

**A only.** AB stays at 100 while BC falls to 70.77. On the sheet the pointer marked C goes 17.54 mm past its target. Choose **Back to frame** and press the right arrow. All seven lengths return to 100 in frame 11. The arrows keep the time offset.

[Open frame 12](https://pliquartz.github.io/les-28-poses/#en-12) and move the slider to 25%. Both targets line up. Do the other five sides still match? Check CD and FG against **Reference** without moving the slider.

Even the instantaneous velocities agree with the rigid model at all 28 original frames. Between frames, one group runs ahead and the other lags behind. The two sides joining the groups get shorter.

</details>

## Essayer hors ligne · Run offline

Décompressez le [ZIP](https://github.com/PliQuartz/les-28-poses/releases/download/v1.0.1/les-28-poses-1.0.1.zip) et ouvrez `index.html`. Le fichier se suffit à lui-même. On commence à la pose 01. Neuf pressions sur la flèche à droite du bouton de lecture mènent à 10. La lecture dure un tour de 35 secondes. Au clavier, utilisez Tabulation puis les flèches sur le curseur.

Extract the [ZIP](https://github.com/PliQuartz/les-28-poses/releases/download/v1.0.1/les-28-poses-1.0.1.zip), open `index.html` and select **EN**. The page works on its own. Press Next nine times from frame 01 to reach 10. Play runs one 35-second loop. Tab to the slider and use the arrow keys to move in steps of 0.5%.

## Refaire la mesure · Reproduce the result

La [preuve en français](PREUVE.md) explique le modèle et encadre le raccourcissement maximal continu entre **29,229 % et 29,231 %**. Le milieu d’un intervalle est une mesure ponctuelle. Les [168 relevés](mesures.csv) couvrent les 28 photos et leurs 28 milieux pour chacun des trois mouvements.

The [proof](PREUVE.md) bounds the largest continuous contraction between **29.229% and 29.231%**. The halfway reading is a sample. The [CSV](mesures.csv) contains 28 frames and 28 midpoints for each of the three motions.

Avec Python 3.10 ou ultérieur, bibliothèque standard seule. Run from the extracted folder with Python 3.10 or later.

```sh
python -B verifier.py
python -B borne.py
```

Le premier programme recalcule 5 600 instants par mouvement. Le second encadre le maximum avec des fractions. Avec Node.js, `python -B verifier.py --interface` compare aussi les calculs de la page. L’option distincte `--ecrire` remplace le fichier `mesures.csv`.

The first check samples 5,600 instants per motion. The second uses rational bounds. With Node.js available, `python -B verifier.py --interface` also checks the browser calculations. The separate `--ecrire` option overwrites `mesures.csv`.

Pour redessiner la fiche uniquement, avec ReportLab 4.4.9, choisissez un nom de sortie libre. Only rebuilding the PDF needs ReportLab 4.4.9. Use a new file name.

```sh
python -B dessiner.py atelier.pdf
```

## Limites · Scope

Modèle géométrique idéal. Aucune force ni perception humaine n’est mesurée. Un autre mouvement pourrait aussi tromper la prise de vue intermédiaire.

This is an ideal geometry model. It measures neither forces nor human perception. Other motions may fool even the extra frame.

[Signaler un écart avec le mouvement, la pose et le pourcentage de temps · Report a mismatch with motion, frame and time offset](https://github.com/PliQuartz/les-28-poses/issues)

PliQuartz · [MIT](LICENSE)
