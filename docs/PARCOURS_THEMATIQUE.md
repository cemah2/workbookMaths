# PARCOURS THÉMATIQUE — les maths pour elles-mêmes, en quatre fils rouges

*Un second plan de lecture du même dépôt. Le README donne l'ordre **commun** avec workbookIA (chaque chapitre de maths juste avant le chapitre de workbookIA qui en a besoin, dans l'ordre du livre de Glassner). Ce document donne l'ordre **mathématique** : quatre fils rouges, chacun lisible de bout en bout, indépendamment du livre. Les chapitres, leurs identifiants et leurs fichiers sont les mêmes ; seul le chemin change.*

## À quoi sert ce plan

L'ordre commun est fait pour avancer dans workbookIA sans jamais manquer d'un outil. Il a un prix : l'algèbre linéaire est éclatée entre les parties II, III, IV et V ; les probabilités entre les parties 0, I, III et VI ; et l'on quitte un sujet pendant des semaines avant d'y revenir. Trois situations où le plan thématique vaut mieux :

1. **Réviser un sujet d'un bloc** avant un examen blanc, un entretien ou le projet de synthèse : on remonte un fil, pas le calendrier.
2. **Combler un trou** : le tableau de chaque fil dit, pour un chapitre, *ce qu'il réutilise* et d'où ça vient. Un calcul qui résiste en M19 se répare souvent en M12c, pas en M18.
3. **Apprendre les maths pour elles-mêmes** : quelqu'un qui ne suit pas workbookIA peut lire un fil entier comme un cours cohérent, avec ses exercices et ses notebooks.

Chaque fil a sa **carte** (générée depuis les prérequis déclarés au syllabus : sur une flèche, la notion qui crée la dépendance), son **idée directrice**, son **origine hors du machine learning** (ces maths ont été inventées pour autre chose, et le savoir aide à les retenir), un **parcours conseillé**, et ses **visuels** (animations des fiches et explorateurs interactifs de `visuels/`).

![La carte globale : quatre colonnes, une par fil, les flèches pleines dans un fil et quelques ponts en pointillés](../visuels/cartes/carte_globale.svg)

*(Sur GitHub, la carte se lit en zoomant ; en local, ouvre le fichier SVG dans un navigateur.)*

---

## Fil 1 · Algèbre linéaire et géométrie

![Carte du fil algèbre linéaire](../visuels/cartes/fil_algebre.svg)

**L'idée directrice.** Un vecteur est une flèche *et* une liste de nombres ; une matrice est un tableau *et* une transformation qui déplace tout le plan d'un coup. Tout le fil consiste à passer d'une vue à l'autre : calculer avec les nombres, comprendre avec la figure. Les grandes étapes : le produit scalaire mesure les angles (R9, M07) ; une matrice agit sur l'espace (M09a, M12a) ; projeter, c'est trouver le plus proche (M12b) ; les vecteurs propres sont les directions que la matrice ne tourne pas (M12c) ; toute matrice est une rotation, un étirement, une rotation (M12d). Les chapitres suivants appliquent cela à des objets plus grands : tableaux à plusieurs axes (M20), itérations (M22), matrices de Gram (M28), rotations en grande dimension (MB3), rang faible (MB4).

**D'où ça vient, où ça sert ailleurs.** La géométrie des Grecs et les coordonnées de Descartes ; les systèmes d'équations de la mécanique céleste (Gauss a inventé les moindres carrés pour retrouver l'astéroïde Cérès) ; les vibrations d'une corde ou d'un pont (les valeurs propres sont des fréquences propres : le pont de Tacoma en 1940) ; la compression d'images (JPEG et la SVD) ; le classement des pages web (le vecteur propre de PageRank, M26) ; la tomographie médicale (reconstruire une image, un système linéaire géant).

**Parcours conseillé.** R9 → M07 → M09a → M12a → M12b → M12c → M12d, puis selon le besoin : M16 (graphes), M20 (tenseurs), M22 (puissances de matrices), M28, MB3, MB4. Compter environ 110 h pour le tronc R9 → M12d en parcours complet.

**Visuels du fil.** Explorateurs : [`produit_scalaire.html`](../visuels/produit_scalaire.html) (R9, M07), [`matrice_2x2.html`](../visuels/matrice_2x2.html) (M09a, M12a, M12c, M12d). Animations : le tour du cercle et la méthode de la puissance (fiche M12c), la SVD en trois temps et l'approximation de rang faible (fiche M12d).

## Fil 2 · Analyse et optimisation

![Carte du fil analyse et optimisation](../visuels/cartes/fil_analyse.svg)

**L'idée directrice.** Remplacer une fonction compliquée par une fonction simple **près d'un point** : une droite (la dérivée, R7), une parabole (Taylor, M05a), un plan (le gradient, M05b), une application linéaire (la jacobienne, M17), une forme quadratique (la hessienne, M19). Puis s'en servir pour descendre : chaque pas de descente de gradient fait confiance à l'approximation locale, et le pas trop grand est exactement celui qui en sort. La convexité (M05a, M10, M13b) est la propriété qui garantit que descendre localement mène au fond global.

**D'où ça vient, où ça sert ailleurs.** Newton et Leibniz cherchaient les vitesses et les tangentes ; Euler et Lagrange, les trajectoires qui minimisent une action (le calcul des variations, ancêtre de toute l'optimisation) ; la méthode de Newton (M05a) sert au GPS et à toute résolution d'équation non linéaire ; la descente de gradient date de Cauchy (1847) ; les multiplicateurs de Lagrange (M13b) gouvernent l'économie (prix comme multiplicateurs) et la mécanique (forces de contrainte) ; la convolution (M21) est le filtrage des signaux, de la radio au traitement d'images.

**Parcours conseillé.** R1 → R2 → R3 → R5 → R6 → R7 (la remise à niveau, qui est ici un vrai cours de calcul) → M05a → M05b → M09b → M10 → M13b → M17 → M18 → M19, et M21 à part (il ne demande que les suites et les matrices). Environ 195 h en parcours complet pour le fil entier, dont 73 h pour la remise à niveau.

**Visuels du fil.** Explorateurs : [`derivee.html`](../visuels/derivee.html) (R7, M05a), [`descente_gradient.html`](../visuels/descente_gradient.html) (M05b, M19), [`convolution.html`](../visuels/convolution.html) (M21). Animations : la sécante qui pivote (fiche R7), Newton et les polynômes de Taylor (fiche M05a), les pas de descente pour deux pas η (fiche M05b), la fenêtre qui glisse et la moyenne mobile (fiche M21).

## Fil 3 · Probabilités et statistique

![Carte du fil probabilités et statistique](../visuels/cartes/fil_proba.svg)

**L'idée directrice.** Deux mouvements inverses. **Du modèle vers les données** : si je connais la loi, que vais-je observer ? (R8, M02a, M02b : lois, espérance, variance ; M03 : conditionner.) **Des données vers le modèle** : j'ai observé, que puis-je dire de la loi ? (M02c : estimer ; M04 : Bayes ; M08 : tester ; M13a : la vraisemblance, qui fait le pont, et dont la log-loss n'est que l'opposé.) Les inégalités de concentration (M11) disent *à quelle vitesse* les données parlent. Les chapitres de la partie VI étendent le tout aux vecteurs gaussiens (M25a), aux variables cachées (M25b), aux suites d'états (M26), aux distances entre lois (M27), puis aux processus de bruitage (MB5) et aux politiques (MB8).

**D'où ça vient, où ça sert ailleurs.** Les jeux de hasard de Pascal et Fermat (1654) ; les erreurs de mesure en astronomie (Gauss et sa courbe) ; les assurances et la démographie (tables de mortalité) ; les sondages et les essais cliniques (M08 : la p-valeur date de Fisher, 1925) ; Bayes (M04) pour le décryptage à Bletchley Park et le filtrage du courrier indésirable ; les chaînes de Markov (M26) inventées pour compter les voyelles d'Eugène Onéguine, puis pour la file d'attente, la génétique et la météo ; le théorème central limite (M02c) qui justifie à peu près toute mesure physique répétée.

**Parcours conseillé.** R8 → M02a → M02b → M02c → M03 → M04 → M08 → M11 → M13a → M14, puis M25a → M25b → M26 → M27 → MB5 → MB8. Environ 120 h pour R8 → M14 en parcours complet.

**Visuels du fil.** Explorateurs : [`tcl.html`](../visuels/tcl.html) (M02c), [`bayes_beta.html`](../visuels/bayes_beta.html) (M04), [`softmax.html`](../visuels/softmax.html) (M13a, M28). Animations : la loi des grands nombres et le théorème central limite (fiche M02c), la loi Beta mise à jour impression après impression (fiche M04), la chaîne de Markov qui oublie son départ (fiche M26).

## Fil 4 · Logique, information et raisonnement

![Carte du fil logique et information](../visuels/cartes/fil_info.svg)

**L'idée directrice.** Un fil court mais transversal. R4 apprend à **dire vrai** : quantificateurs, implication, contraposée, récurrence, et à rédiger une démonstration courte, compétence que tous les ∂ du dépôt exercent ensuite. M06 apprend à **compter l'incertitude** : l'information d'un événement est $-\log_2 p$, l'entropie est l'information moyenne, et la cross-entropy dit ce que coûte une mauvaise croyance ; la divergence KL, l'excédent, est l'objet qui revient dans la log-loss (M13a), la régularisation des VAE (M25b), les GAN (M27) et le RLHF (MB8). MB2 (information mutuelle ponctuelle) et MB6 (attribuer équitablement, la valeur de Shapley) sont deux applications de ce regard « qu'est-ce qui apporte de l'information, et combien ? ».

**D'où ça vient, où ça sert ailleurs.** La logique d'Aristote à Boole et Frege ; la théorie de l'information de Shannon (1948), écrite pour les lignes téléphoniques, qui donne la limite de toute compression (zip, MP3) et de tout code correcteur (le CD, la 5G, les sondes spatiales) ; l'entropie de Boltzmann en physique ; la valeur de Shapley (1953), une solution de théorie des jeux coopératifs utilisée pour partager des coûts d'infrastructure ou des sièges de vote.

**Parcours conseillé.** R4 → M06, puis MB2 et MB6 quand leurs prérequis des autres fils sont là (M12d pour MB2, M03 et M13a pour MB6). Environ 25 h pour R4 et M06.

**Visuels du fil.** Explorateur : [`entropie.html`](../visuels/entropie.html) (M06).

---

## Trois itinéraires courts

Pour un objectif précis, un fil entier est trop long. Trois chemins de cinq à sept chapitres, avec ce qu'on sait faire à l'arrivée :

| Objectif | Chemin (durée en parcours complet) | À l'arrivée |
|---|---|---|
| **Comprendre vraiment la descente de gradient** | R7 → M05a → M05b → M12c (§ hessienne) → M19 (≈ 70 h) | pourquoi $-\nabla f$, pourquoi un pas trop grand diverge (2 / λ max), pourquoi un conditionnement élevé fait zigzaguer, ce que change le moment |
| **Comprendre l'ACP et la SVD** | R9 → M07 → M09a → M12a → M12b → M12c → M12d (≈ 110 h) | pourquoi les axes principaux sont des vecteurs propres de la covariance, ce que mesure la variance expliquée, pourquoi une image se compresse en rang faible |
| **Comprendre une loss comme une vraisemblance** | R8 → M02b → M03 → M04 → M06 → M13a (≈ 75 h) | pourquoi la MSE suppose du bruit gaussien, pourquoi la log-loss est une cross-entropy, ce qu'est le MAP et en quoi la régularisation est un a priori |

## Les tables : ce que chaque chapitre apporte et réutilise

Pour chaque fil, dans l'ordre conseillé : les notions principales que le chapitre enseigne (quatre au plus), et les chapitres d'où viennent ses prérequis, avec la notion concernée. C'est l'index à ouvrir quand un calcul résiste.

<!-- wbm:fils -->

*Tables générées par `python tools/visuels/cartes.py` depuis `docs/syllabus/data` : ne pas modifier à la main.*

### Algèbre linéaire et géométrie

| Chapitre | Ce qu'il apporte | Ce qu'il réutilise |
|---|---|---|
| **R9** · Géométrie du plan, vecteurs et trigonométrie | repère, coordonnées · distance entre deux points · vecteur, coordonnées d'un vecteur · somme de vecteurs, produit par un nombre | **R2** (valeur absolue et distance) · **R1** (racines carrées) · **R3** (fonctions affines) · **R7** (dérivation, règle de la chaîne) |
| **M07** · Vecteurs et géométrie de ℝⁿ | vecteurs de ℝⁿ · normes L1, L2, L∞ · distances · produit scalaire | **R9** (vecteurs du plan, norme, produit scalaire…) · **R4** (Σ, raisonnements) · **R3** (polynôme du second degré, discriminant) · **M02c** (moyenne et variance empiriques, inégalité de Bienaymé-Tchebychev) |
| **M09a** · Matrices et systèmes linéaires | matrices, formes · produit matrice-vecteur et matriciel · coût d'un produit matriciel · produit de Hadamard | **R2** (systèmes 2 × 2, calcul littéral) · **R4** (Σ) · **M07** (vecteurs de ℝⁿ, produit scalaire, one-hot) · **M02c** (moyenne, écart-type) |
| **M12a** · Espaces vectoriels et applications linéaires | espace vectoriel, sous-espace · combinaison linéaire, famille génératrice · indépendance linéaire · base et dimension | **M09a** (pivot de Gauss, forme échelonnée réduite,…) · **M07** (vecteurs de ℝⁿ, combinaisons linéaires, p…) · **R4** (raisonnements, ensembles) · **R7** (dérivée d'un polynôme) |
| **M12b** · Orthogonalité et projections | produits scalaires généraux, matrices symétriqu… · bases orthonormées · matrices orthogonales · procédé de Gram-Schmidt | **M12a** (base, dimension, rang, noyau et image) · **M09b** (équations normales, matrice chapeau) · **M07** (produit scalaire, normes, projection sur…) · **M02a** (intégrales) |
| **M12c** · Valeurs propres et matrices symétriques | déterminant · trace · polynôme caractéristique · valeurs et vecteurs propres | **M12a** (base, rang, noyau, changement de base) · **M12b** (bases orthonormées, matrices orthogonales) · **M02c** (matrice de covariance empirique) · **M10** (fonctions convexes de plusieurs variables) |
| **M12d** · SVD et analyse en composantes principales | décomposition en valeurs singulières · interprétation géométrique · normes de Frobenius et spectrale d'une matrice · approximation de rang faible | **M12c** (valeurs propres, théorème spectral, quoti…) · **M12b** (projection orthogonale, bases orthonormées) · **M12a** (rang, noyau, image) · **M02c** (moyenne, matrice de covariance, standardi…) |
| **M16** · Applications affines, graphes et variance d'un produit | application affine de ℝⁿ dans ℝᵐ · nombre de paramètres d'une application affine · coordonnées homogènes · graphe orienté | **M09a** (Z = XW + b, produit de Hadamard) · **M12a** (applications affines, composition et prod…) · **M12c** (matrices triangulaires, valeurs propres d…) · **M02b** (variance, indépendance, variance d'une so…) |
| **M20** · Tenseurs, axes et estimateurs pondérés | tableau à k dimensions · réductions le long d'axes, keepdims, diffusion · notation d'Einstein, einsum, coût d'une contrac… · moyenne et variance le long d'axes, ddof | **M02c** (moyenne, variance, ddof, z-score, standar…) · **M02b** (loi de Bernoulli, espérance, variance d'u…) · **M12b** (projection orthogonale, matrice de projec…) · **M09a** (produit matriciel, coût d'un produit) |
| **M22** · Récurrences vectorielles, rayon spectral et normes de matrices | récurrence linéaire vectorielle avec entrée x_{… · puissances d'une matrice diagonalisable ; valeu… · nombres complexes · rayon spectral d'une matrice quelconque ; Aᵗ →… | **R5** (suites géométriques) · **R6** (exponentielle et logarithme) · **M02c** (loi des grands nombres) · **M06** (inégalité de Jensen) |
| **M28** · Matrice de Gram, montée sur l'entrée et lois tronquées | matrice de Gram d'une famille de vecteurs · matrice des moments d'ordre 2 · distances et matrice de Gram · une matrice de Gram détermine la configuration… | **R9** (cosinus, radians, périodicité) · **M02b** (loi catégorielle, tirage catégoriel par i…) · **M02c** (matrice de covariance, avec le facteur 1/n) · **M03** (loi conditionnelle) |
| **MB3** · Rotations, moyennes pondérées et softmax en ligne | formules d'addition cos(a ± b) et sin(a ± b), d… · rotations du plan · rotations de l'espace autour des trois axes · encodage d'une variable cyclique | **R4** (Σ, sommes doubles, raisonnement par récur…) · **R5** (suites géométriques, moyenne exponentielle) · **R6** (exponentielle et logarithme, échelles log…) · **R8** (probabilités d'issues équiprobables) |
| **MB4** · Rang faible et recherche d'information | factorisation de rang · non-unicité · rang effectif d'une matrice mesurée · appliquer une matrice factorisée | **R8** (dénombrement, combinaisons, espérance d'u…) · **R6** (ln et ses propriétés, la cote et le logit) · **R7** (limites, dérivée, sens de variation) · **M02a** (sommes de Riemann, encadrer une aire par…) |

### Analyse et optimisation

| Chapitre | Ce qu'il apporte | Ce qu'il réutilise |
|---|---|---|
| **R1** · Nombres et calcul | ℕ, ℤ, ℚ, ℝ et la droite numérique · priorités des opérations · nombres négatifs · distributivité | — |
| **R2** · Calcul littéral et équations | variables et expressions · substitution · réduire · développer | **R1** (fractions et priorités, puissances) |
| **R3** · Fonctions | fonction, image, antécédent · ensemble de définition · courbe représentative · lecture graphique | **R2** (développer, factoriser, identités remarqu…, équations et intervalles) |
| **R5** · Suites | suite, terme, indice · définition explicite et par récurrence · suite arithmétique, raison · suite géométrique, raison | **R4** (Σ et récurrence) · **R1** (puissances) · **R3** (fonctions affines) |
| **R6** · Exponentielle et logarithmes | croissance exponentielle · propriétés de exp · le nombre e · logarithme népérien | **R1** (puissances) · **R3** (fonctions, réciproque) · **R5** (suites géométriques, limite d'une suite) |
| **R7** · Limites et dérivation | limite en un point et à l'infini · asymptotes · continuité · théorème des valeurs intermédiaires, dichotomie | **R3** (fonctions de référence, composition) · **R6** (exponentielle et logarithme) · **R5** (limite d'une suite) |
| **M05a** · Dérivées, Taylor et calcul numérique | dérivée seconde · convexité en une variable · extrema locaux et globaux · polynômes de Taylor, reste | **R7** (dérivées, variations, tangente) · **R5** (suites, limites, récurrence) · **R6** (exp et ln, croissances comparées) · **R1** (notation scientifique) |
| **M05b** · Fonctions de plusieurs variables et gradient | fonctions de plusieurs variables · surfaces et lignes de niveau · dérivées partielles · gradient | **R7** (dérivées, règle de la chaîne) · **R9** (produit scalaire, norme, angle) · **M05a** (dérivée seconde, convexité, différences finies) |
| **M09b** · Moindres carrés et régularisation | risque empirique · gradients de aᵀw et de wᵀAw · moindres carrés · équations normales | **M09a** (matrices, transposée, inverse, pivot de G…) · **M07** (normes, produit scalaire, projection sur…) · **M05b** (gradient, point critique) · **M04** (vraisemblance, MAP) |
| **M10** · Séparabilité linéaire et convexité | ensembles convexes · fonctions convexes et strictement convexes de p… · enveloppe convexe · séparabilité linéaire | **M07** (hyperplans, distance à un hyperplan, Cauc…) · **M09a** (produit matriciel) · **R4** (raisonnement par récurrence) · **R6** (sigmoïde, tanh) |
| **M13b** · Optimisation sous contraintes et SVM | optimisation sous contraintes · multiplicateurs de Lagrange · conditions KKT · dualité | **M10** (marge géométrique, astuce du biais, sépar…) · **M05b** (gradient, lignes de niveau) · **M12c** (matrices définies positives, quotient de…) · **M12d** (axes principaux) |
| **M17** · Jacobienne et règle de la chaîne | jacobienne · approximation linéaire d'une application de ℝⁿ… · jacobienne diagonale d'une fonction appliquée c… · règle de la chaîne multivariée | **M05b** (dérivées partielles, gradient) · **R7** (règle de la chaîne en une variable, dériv…) · **R6** (exponentielle, logarithme, tanh) · **M09a** (produit matriciel et formes, produit de H…) |
| **M18** · Différentiation automatique et calcul matriciel | graphe de calcul d'une formule, variables inter… · règle de la chaîne sur un graphe · mode direct · mode inverse | **M17** (règle de la chaîne multivariée, jacobienn…, gradient en ligne et gradient de la forme…) · **M16** (somme sur les chemins d'un graphe sans cy…) · **M09b** (gradients de aᵀw et wᵀAw) · **M12c** (trace, déterminant, tr(A x xᵀ)) |
| **M19** · Hessienne, conditionnement et convergence | hessienne d'une fonction de n variables, symétr… · Taylor d'ordre 2 à plusieurs variables · nature d'un point critique par les valeurs prop… · itération linéaire x ← M x + c | **M05b** (dérivées partielles secondes, points crit…) · **M05a** (Taylor en une variable, choix du pas des…) · **M12c** (valeurs propres, théorème spectral, forme…) · **M12d** (conditionnement) |
| **M21** · Convolution, matrices de Toeplitz et équivariance | convolution de deux suites · corrélation croisée · pochoirs de différences finies · matrice de Toeplitz d'une convolution ; matrice… | **R1** (partie entière ⌊x⌋ et ⌈x⌉) · **R2** (fonction signe) · **R3** (polynômes) · **R4** (sommes Σ, raisonnement par récurrence) |

### Probabilités et statistique

| Chapitre | Ce qu'il apporte | Ce qu'il réutilise |
|---|---|---|
| **R8** · Probabilités de base | expérience aléatoire, univers, issue · événement, complémentaire, union, intersection · probabilité, équiprobabilité · P(A ∪ B) | **R4** (ensembles, Σ) · **R1** (fractions) |
| **M02a** · Intégrales et densités | aire sous une courbe, sommes de Riemann · primitives · intégrale, théorème fondamental · intégration par parties | **R7** (dérivées usuelles et règle de la chaîne, limites en l'infini) · **R4** (Σ) · **R6** (exp et ln) · **R8** (probabilité d'un événement) |
| **M02b** · Variables aléatoires et lois usuelles | espace probabilisé · lois discrètes · lois continues · espérance d'une variable continue | **R8** (variable aléatoire discrète, espérance, v…, dénombrement, coefficients binomiaux) · **M02a** (intégrale, densité, fonction de répartiti…, intégrales impropres) · **R5** (suites géométriques et leurs sommes) |
| **M02c** · Échantillons et estimation | statistiques descriptives · z-score, standardisation · échantillon i.i.d. · tirages avec et sans remise | **M02b** (espérance, variance, variance d'une somme, loi normale, fonction Φ) · **M02a** (quantiles) · **R4** (Σ) · **R9** (produit scalaire, norme) |
| **M03** · Probabilités conditionnelles | probabilité jointe · probabilité marginale · tableau de contingence · probabilité conditionnelle | **R8** (probabilités, arbres, indépendance d'évén…) · **R1** (moyenne harmonique et moyenne pondérée) · **M02a** (aire, méthode des trapèzes) · **M02c** (corrélation) |
| **M04** · Bayes, vraisemblance et loi Beta | formule de Bayes · a priori, vraisemblance, évidence, a posteriori · mise à jour séquentielle · hypothèses multiples | **M03** (probabilité conditionnelle, probabilités…) · **M02b** (loi binomiale) · **M02a** (densité, intégrale) · **R6** (logarithmes) |
| **M08** · Tests statistiques | hypothèse nulle et alternative · statistique de test · p-valeur · test binomial exact | **R8** (dénombrement, combinaisons) · **M02b** (loi binomiale, loi normale, Φ) · **M02c** (erreur type, intervalle de confiance, boo…) · **M04** (vraisemblance, Bayes) |
| **M11** · Logique, induction et inégalités de concentration | déduction, validité, solidité · modus ponens, modus tollens et sophismes formels · ensembles et contre-exemples · induction et ses pièges | **R4** (propositions, quantificateurs, implicatio…) · **R5** (suites définies par récurrence) · **R6** (exp et ln) · **M02b** (espérance, variance, lois exponentielle e…) |
| **M13a** · Vraisemblance et régression logistique | maximum de vraisemblance · log-vraisemblance · log-loss = moins la log-vraisemblance · régression logistique | **M04** (vraisemblance, MAP, lissage de Laplace, l…) · **M06** (entropie, cross-entropy, information mutu…) · **R6** (sigmoïde, logit, cote) · **M05a** (dérivée seconde, convexité en 1D) |
| **M14** · Les maths des ensembles | queue de la loi binomiale · borne de Chernoff · variance d'une moyenne de variables corrélées · (1 + x/n)ⁿ → eˣ | **M02b** (loi binomiale) · **M02c** (covariance, variance d'une somme, matrice…) · **M05a** (développements de Taylor, ln(1 + u)) · **M11** (inégalité de Hoeffding, méthode de Cherno…) |
| **M25a** · Gaussienne multivariée, conditionnement et divergence KL | loi normale multivariée N(μ, Σ) · vecteur gaussien · changement de variable multivarié · transformations affines | **R9** (cosinus, sinus, radians) · **M02a** (intégration par parties, intégrales impro…) · **M02b** (loi normale, changement de variable en di…) · **M02c** (matrice de covariance empirique, estimate…) |
| **M25b** · Variables latentes et ELBO | variable latente, espace latent, processus géné… · modèle graphique orienté · vraisemblance marginale p(x) = Σ_z p(z) p(x | z) · mélange de lois | **M02a** (intégration par parties) · **M02b** (espérance d'une variable continue, théorè…) · **M04** (formule de Bayes, probabilités totales, l…) · **M05a** (log-sum-exp stable) |
| **M26** · Chaînes de Markov et équation de Bellman | chaîne de Markov finie · convention ligne pour les lois · ‖P‖∞ = 1 et ρ(P) = 1 ; loi stationnaire π = πP,… · chaîne irréductible, apériodique | **R5** (suites géométriques et leur somme, actual…) · **R6** (logarithmes) · **M02b** (loi géométrique et son espérance, loi nor…) · **M02c** (loi des grands nombres, erreur type d'une…) |
| **M27** · Jeux et distances entre lois | jeu à deux joueurs à somme nulle · l'ordre compte · stratégies mixtes · théorème minimax de von Neumann | **M02a** (intégrales, changement de variable, fonct…) · **M02b** (espérance d'une variable discrète, indépe…) · **M02c** (biais d'un estimateur, variance d'une moy…) · **M04** (formule de Bayes, a priori et a posterior…) |
| **MB5** · Les maths de la diffusion | rappels de M25a et de M25b, sans les refaire · récurrence linéaire gaussienne x_t = a_t x_{t−1… · produits cumulés · processus autorégressif d'ordre 1, x_t = a x_{t… | **R4** (somme télescopique) · **R5** (suite géométrique et sa somme, somme infi…) · **R6** (logarithme d'un produit, log₁₀, tanh, cot…) · **R7** (dérivée, tangente) |
| **MB8** · Gradient de politique | fonction score d'une loi s_θ(x) = ∂_θ ln p_θ(x) · information de Fisher I(θ) = Var(s_θ) = −E[∂²_θ… · la dérivée d'une espérance par le score · variables de contrôle | **R3** (fonction du second degré) · **R5** (suite et série géométriques) · **R7** (dérivée d'un logarithme et d'une composée) · **M02a** (intégration par parties ; une valeur moye…) |

### Logique, information et raisonnement

| Chapitre | Ce qu'il apporte | Ce qu'il réutilise |
|---|---|---|
| **R4** · Logique, ensembles, Σ et Π | proposition, connecteurs et, ou, non · table de vérité · implication, réciproque, contraposée, équivalen… · quantificateurs ∀ et ∃ et leur négation | **R2** (équations et inéquations) · **R3** (fonctions) |
| **M06** · Théorie de l'information | information de Shannon · bits et nats · entropie · entropie conjointe et conditionnelle | **R6** (logarithmes, bits) · **M03** (probabilités jointes et conditionnelles) · **M02b** (espérance d'une variable discrète) · **M05a** (convexité) |
| **MB2** · Cooccurrences, PMI et embeddings | numération en base 2 et en base 16 · information mutuelle ponctuelle d'une table joi… · l'information mutuelle · borne PMI(x, y) ≤ min(−ln p(x), −ln p(y)), atte… | **R1** (puissances de 2 et de 10, moyenne pondérée) · **R4** (notations Σ) · **R6** (logarithmes ln et log₂, bits et nats, sig…) · **R8** (combinaisons C(n, 2), simulation avec une…) |
| **MB6** · Shapley, intégrales de chemin et équité | jeu coopératif à n joueurs · poids d'une coalition de taille s, s!(n − 1 − s… · estimer par des ordres tirés au hasard · jeux de vote pondéré [q ; w₁, …, w_n] et indice… | **R3** (fonction affine passant par deux points) · **R4** (parties d'un ensemble et leur nombre 2^n,…) · **R8** (principe multiplicatif, factorielle, comb…) · **M02a** (intégrale, théorème fondamental, méthodes…) |
<!-- wbm:end fils -->

## Comment ce plan s'articule avec l'ordre commun

- Les deux plans utilisent les mêmes chapitres : un chapitre fait dans un fil est fait pour l'ordre commun, et inversement. Le tableau de bord (`mon_travail/suivi/tableau_de_bord.md`) reste l'unique endroit où l'on coche.
- Les examens blancs CP0 à CP6 et le projet de synthèse suivent les parties de workbookIA ; en lecture thématique, on peut les passer quand les chapitres qu'ils couvrent sont faits (leur README le dit).
- `python tools/start_chapter.py <id>` prépare un chapitre quel que soit le plan suivi.
- Les cartes se régénèrent par `python tools/visuels/cartes.py` quand le syllabus change ; les visuels sont listés dans [`visuels/README.md`](../visuels/README.md).
