# TP1.5.1 – Benchmark des traitements OpenCV

## Objectifs

- Mesurer le coût individuel des traitements.
- Identifier le moment où le CPU devient le facteur limitant.
- Distinguer le temps d'attente d'une image du temps de traitement.
- Comprendre l'impact de la résolution sur les performances.

## Protocole expérimental

Pour isoler l'impact des traitements, nous conserverons dans un premier temps une résolution de 640 × 480 et une fréquence imposée de 60 FPS, avec un éclairage suffisant et sans affichage.
|Test |	Traitements successifs|
|-----|-----------------------|
|A|	Acquisition seule|
|B|	Conversion en niveaux de gris|
|C| B + flou gaussien 5 × 5|
|D|	C + seuillage Otsu|
|E|	D + détection des contours|
|F| E + filtrage des contours par aire|

# TP1.5.2.1

## Objectifs
Analyse statistique de la variabilité des temps de traitement individuels 
Calcul des min, mean, med, max, ecart-type, percentile 95 et 99

