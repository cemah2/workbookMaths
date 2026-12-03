# AMÉLIORATION — audit pédagogique et feuille de route visuelle

*Écrit le 2026-12-03 (session 80), à la demande de l'apprenant : relire le dépôt **en sortant du contexte du livre de Glassner** (l'ordre de workbookIA), le juger comme un cours de mathématiques en soi, et l'améliorer pour un apprentissage fluide : schémas, animations, manipulations. Ce document garde le diagnostic, ce qui a été fait, et ce qui reste à faire tranche par tranche, pour que les sessions suivantes reprennent sans relire tout le dépôt.*

## 1. Diagnostic

### Ce qui est solide (à ne pas toucher)

- **Le texte des fiches.** 49 chapitres, 2,6 Mo de cours en français : intuition, définition, exemple chiffré refait à la main, propriété, démonstration repliée, lien avec le ML, pièges récapitulés. La progression « concret d'abord, dimension 2 avant n » est tenue. Les fiches de R7, M05b, M12c lues en entier sont d'un niveau de manuel.
- **L'outillage d'apprentissage actif.** `wbm.check` (fractions, expressions, intervalles sans révéler la réponse), les 🔮 « prédire avant d'exécuter », la librairie `mymath` testée contre NumPy, SciPy et SymPy, les trois niveaux d'indices, les grilles de relecture des démonstrations, les flashcards. C'est rare et précieux.
- **La rigueur de production.** Solutions exécutées, re-résolution à l'aveugle, 6 000 tests, formules lisibles sur GitHub, identifiants stables. Toute amélioration doit passer par les mêmes contrôles (`pytest tests/infra`, `tools/mdmath.py --check`).

### Ce qui manque pour un apprentissage fluide

1. **Rien ne bouge.** 292 figures, toutes statiques, toutes produites par matplotlib avec les mêmes réglages : zéro animation, zéro visuel manipulable. Or les notions centrales du cours sont des **processus** (une sécante qui pivote, une descente qui zigzague, une loi qui se met à jour, un vecteur propre qui s'aligne, un noyau qui glisse, une chaîne qui oublie). Les lire en texte, c'est reconstruire le film dans sa tête ; le voir une fois économise une heure et fixe l'image.
2. **Pas de manipulation.** Le notebook vérifie et calcule, mais le temps entre « je change un paramètre » et « je vois l'effet » est long (éditer une cellule, l'exécuter, lire une sortie). Un curseur donne ce retour en un dixième de seconde, ce qui change la nature de l'exploration : on essaie dix valeurs au lieu d'une.
3. **La structure est celle du livre de Glassner, pas celle des mathématiques.** L'algèbre linéaire est éclatée sur quatre parties (M07, M09a, M12a à M12d, M16, M20, M22), les probabilités sur quatre aussi. C'est voulu (l'ordre commun avec workbookIA) et il faut le garder, mais il manque **le second plan** : une carte qui montre les fils, les dépendances réelles entre chapitres, et des parcours thématiques pour réviser, combler un trou ou apprendre les maths pour elles-mêmes.
4. **Le mur de texte.** Une fiche fait 30 à 100 Ko ; les sections s'enchaînent sans respiration visuelle autre que les figures calculées et les encadrés. Il manque un niveau intermédiaire entre la phrase et la figure : **l'image mentale** (une métaphore juste, en trois lignes, qui donne quelque chose à voir avant la définition) et le **schéma d'idée** (un dessin qui n'est pas un graphe de fonction : une carte, un diagramme, un « même objet vu de quatre façons »).
5. **Les motivations viennent presque toutes du ML.** C'est le contrat du dépôt, et il est tenu. Mais une notion s'ancre mieux quand on sait d'où elle vient et où elle sert ailleurs : Gauss et Cérès pour les moindres carrés, Tacoma pour les valeurs propres, Shannon et les lignes téléphoniques pour l'entropie, Markov et Onéguine pour les chaînes. Quelques phrases suffisent ; elles manquaient.
6. **Petits points de forme.** Les GIF et les pages HTML ne sont pas rendus par GitHub de la même façon que les PNG (un GIF l'est, une page HTML ne l'est pas) : il faut dire au lecteur où et comment ouvrir chaque chose, et offrir le chemin « dans le notebook » qui marche partout, Colab compris.

## 2. Ce que cette session a fait (tranche 1)

| Ajout | Où | Pour quoi |
|---|---|---|
| **14 animations GIF** dans 9 fiches (R7, M05a ×2, M02c ×2, M04, M05b, M12c ×2, M12d ×2, M21 ×2, M26), chacune sous la figure statique qu'elle prolonge, avec une légende complète | `chapitres/<dir>/figures/*.gif`, scripts `tools/chapters/anim_<id>.py`, kit `anim_kit.py`, `anim_all.py` | voir le processus ; GitHub, JupyterLab et VS Code jouent un GIF dans le Markdown ; chaque fichier reste sous 1,5 Mo (palette partagée, peu d'images) |
| **9 explorateurs interactifs** autonomes (HTML + JS, aucune dépendance, aucune connexion) : dérivée, produit scalaire, TCL, Bayes-Beta, descente de gradient, entropie et KL, matrice 2 × 2, convolution, softmax ; chacun finit par une liste « À observer » qui est un exercice | `visuels/*.html`, index `visuels/README.md`, `wbm.visuel("nom")` pour l'afficher dans un notebook | manipuler : un curseur, un retour immédiat ; les mêmes exemples que les fiches (A = (1 2 ; 3 2), x² − 2x en 3, l'imprimante Beta(2, 8)…) |
| **Encadrés 🎞️ « Voir et manipuler »** dans 19 fiches, et **🧭 « Image mentale »** (12 paragraphes) dans les 9 fiches animées | `01_fiche.md` | dire quoi ouvrir et quand ; donner quelque chose à voir avant la définition |
| **Cartes de notions** (SVG, générées depuis les prérequis du syllabus) : une carte globale en quatre fils rouges, une carte par fil avec la notion sur chaque flèche | `visuels/cartes/`, `tools/visuels/cartes.py` | montrer la structure mathématique du cours, indépendante de l'ordre du livre |
| **Plan thématique** : quatre fils rouges (idée directrice, origine hors ML, parcours conseillé, visuels), trois itinéraires courts, et les tables « ce qu'il apporte / ce qu'il réutilise » générées | `docs/PARCOURS_THEMATIQUE.md` | réviser un sujet d'un bloc, combler un trou, apprendre pour soi |
| **Garde-fous** : 38 tests (explorateurs autonomes, GIF légers et légendés, index et tables à jour, cartes complètes) | `tests/infra/test_visuels.py` | que la suite ne se dégrade pas |

Ce qui n'a **pas** changé : aucun ID, aucun stub `mymath`, aucune bonne réponse, aucun exercice, aucun notebook. Les ajouts sont additifs ; `tools/syllabus.py check` et `pytest tests/infra` restent verts.

## 3. Feuille de route : partie par partie

Chaque tranche suit la même recette : (1) animer ce qui est un processus, (2) rendre manipulable ce qui a un paramètre, (3) une image mentale par notion-clé, (4) un schéma d'idée là où le texte compare ou classe, (5) une phrase d'origine hors ML. Toujours additif, toujours vérifié par `pytest tests/infra` et `tools/mdmath.py --check`.

### Tranche 2 · Partie 0 (R0 à R9) : le socle, pour un public « lycée lointain » — ✅ faite (session 80, suite)

C'est là que la fluidité compte le plus : le lecteur est le moins armé et les fiches sont longues. **Fait** : 8 animations (R1 zoom sur la droite numérique ; R2 le carré de (a + b)² ; R5 qⁿ selon q et le lissage ; R6 croissances comparées ; R7 dichotomie ; R8 une loi simulée ; R9 cercle trigonométrique), 6 explorateurs (balance d'une équation, transformer une courbe, Σ pas à pas, suites, échelle logarithmique, arbre de probabilités), encadrés 🎞️ dans R1 à R9 et 🧭 dans les fiches animées, et la **carte du chapitre** en tête de chacune des 49 fiches (générée, `tools/visuels/cartes_chapitre.py`). Faits ensuite : les schémas d'idée (carré logique de R4, machine dans une machine de R3) et l'explorateur des ordres de grandeur (R1).

- **R1** : animation « la droite numérique qu'on zoome » (fractions, décimaux, notation scientifique) ; explorateur *ordres de grandeur* (curseur sur un exposant, un objet connu à chaque puissance de 10).
- **R2** : explorateur *équation en équilibre* (une balance : on fait la même chose des deux côtés) ; GIF « développer, c'est découper un rectangle » (l'identité (a + b)² en aires).
- **R3** : explorateur *transformer une courbe* (f(x − a), f(x) + b, k·f(x), f(k·x) sur une courbe de référence, curseurs) ; GIF « composition : une machine dans une machine ».
- **R4** : schéma d'idée *implication, réciproque, contraposée* (un carré logique) ; explorateur *Σ pas à pas* (on voit la somme s'accumuler).
- **R5** : GIF « suite géométrique sur l'écran » (le terme général qui s'écrase ou explose selon q) ; explorateur *moyenne mobile et exponentielle* (curseur sur le poids).
- **R6** : explorateur *échelle log* (bascule linéaire ↔ logarithmique sur des données réelles : populations, tailles de fichiers) ; GIF « 2ˣ contre x² contre x » (croissances comparées, le zoom arrière).
- **R7** : fait (sécante, dérivée) ; ajouter un GIF *dichotomie* (l'intervalle qui se coupe en deux).
- **R8** : explorateur *arbre de probabilités* (on règle les probabilités des branches, les feuilles se recalculent) ; GIF « loi binomiale quand n grandit » (pont vers M02c).
- **R9** : fait (produit scalaire) ; GIF *cercle trigonométrique* (le point qui tourne, cos et sin qui se déroulent en courbes).
- Transversal : ✅ la **carte du chapitre** en tête de chaque fiche (ce qu'il réutilise, ses sections, où il resservira), générée depuis le syllabus pour les 49 chapitres.

### Tranche 3 · Partie I (M02a à M06) — ✅ faite (session 80, suite)

**Fait** : 6 animations (M02a sommes de Riemann ; M02b Poisson selon λ et binomiale selon n ; M04 Bayes en effectifs sur 1 000 roulements ; M05b plan tangent en 3D ; M06 entropie d'une pièce), 5 explorateurs (densité et fonction de répartition, galerie de lois, tableau de contingence avec Simpson, choix du pas h, dérivée directionnelle), encadrés 🎞️ dans M02a, M02b, M03 (nouveaux) et M04, M05a, M05b, M06 (étendus), 🧭 dans M02a, M02b, M03, M04, M06. Reliquats faits ensuite : l'explorateur *bootstrap* (M02c) et le GIF *code préfixe* (M06).

- **M02a** : GIF *sommes de Riemann* (les rectangles qui s'affinent) ; explorateur *densité et fonction de répartition* (on déplace un intervalle, l'aire et la probabilité se lisent).
- **M02b** : explorateur *galerie de lois* (Bernoulli, binomiale, Poisson, uniforme, exponentielle, normale ; curseurs sur les paramètres, espérance et variance affichées) ; GIF « somme de deux dés = convolution » (pont vers M21).
- **M02c** : fait (LGN, TCL) ; explorateur *bootstrap* (rééchantillonner sous les yeux).
- **M03** : explorateur *tableau de contingence* (on remplit quatre cases, toutes les probabilités conditionnelles se mettent à jour ; le paradoxe de Simpson en deux tableaux) ; schéma d'idée *jointe, marginale, conditionnelle* (le même tableau lu trois fois).
- **M04** : fait (Beta) ; GIF *Bayes en aires* animé (la bande qui se rétrécit quand on conditionne).
- **M05a** : fait (Taylor, Newton) ; explorateur *choix du pas h* (erreur de troncature contre erreur d'arrondi, le creux en V sur une échelle log-log).
- **M05b** : fait (descente) ; GIF *plan tangent* (la surface et son plan qui se touchent, la caméra tourne) ; explorateur *dérivée directionnelle* (on tourne la direction, la pente se lit).
- **M06** : fait (entropie) ; GIF *construction d'un code préfixe* (l'arbre qui se remplit, Kraft) ; explorateur *perplexité d'un modèle de langue jouet*.

### Tranche 4 · Partie II (M07 à M11) — ✅ faite (session 80, suite)

**Fait** : 7 animations (M07 la grande dimension, normes et angles qui se concentrent ; M08 le test par permutation joué, et le seuil entre deux cloches ; M09a le pivot de Gauss pas à pas ; M09b la projection de y en 3D, caméra tournante ; M10 l'enveloppe convexe enroulée, puis deux enveloppes qui se chevauchent ; M11 la bande de Hoeffding qui se resserre), 4 explorateurs (k-means, moindres carrés à la main, séparabilité et marge, bandits à trois bras), encadrés 🎞️ dans M08, M09b, M10, M11 (nouveaux) et M07, M09a (étendus), 🧭 dans les six fiches. Faits ensuite : le schéma d'idée *une matrice vue de quatre façons* (M09a) et Thompson dans l'explorateur des bandits ; écarté : le GIF *features polynomiales et overfitting* (M09b, frontière ∂ du chapitre 9 de workbookIA).

- **M07** : GIF *la grande dimension* (2 000 vecteurs gaussiens, n de 1 à 500 : ‖X‖/√n se concentre autour de 1, l'angle entre deux vecteurs autour de 90°) ; explorateur *k-means* (quatre nuages dont un anneau et un nuage sans groupes, k, les deux demi-pas, l'inertie, Voronoï, centres à placer au clic).
- **M08** : GIF *test par permutation* (les 9 hauteurs rebattues, l'histogramme des écarts, les 126 répartitions, la p-valeur) ; GIF *erreurs de type I et II* (deux cloches, un seuil qui glisse, α et β en aires) ; la fiche renvoie aux explorateurs *TCL* et *contingence*.
- **M09a** : fait (matrice 2 × 2) ; GIF *pivot de Gauss pas à pas* (pivot encadré, ligne surlignée, opération écrite, solution lue) ; reste le schéma d'idée *une matrice vue de quatre façons*.
- **M09b** : explorateur *moindres carrés* (droite à régler par curseurs ou poignées, carrés des résidus en aires, Σ rᵢ = 0 et Σ rᵢ xᵢ = 0 à l'optimum, R², point aberrant, droite des valeurs absolues) ; GIF *projection de y sur le plan des colonnes* (3D, caméra tournante, vue par la tranche).
- **M10** : explorateur *séparabilité* (les nuages de la fiche, w et b, scores, enveloppes convexes, bandes de marge, la plus grande marge 1,3, point ajouté qui casse la séparabilité) ; GIF *enveloppe convexe* (la ficelle enroulée sommet après sommet).
- **M11** : explorateur *bandits* (trois machines 0,6 · 0,5 · 0,35, barres de Hoeffding de niveau δ réglable, gloutonne / ε-gloutonne / UCB / uniforme, regret cumulé, derniers tirages) ; GIF *rayon de confiance* (Hoeffding contre Tchebychev sur 2 000 lancers, échelle log).

### Tranche 5 · Partie III (M12a à M14) — ✅ faite (session 80, suite)

**Fait** : 6 animations (M12a le changement de base, la grille qui se déforme autour d'un vecteur immobile ; M12b Gram-Schmidt dans ℝ³ ; M12c une forme quadratique dont λ₂ passe de 1 à −4, ellipses, droites, hyperboles, cuvette, gouttière, selle ; M13a la vraisemblance gaussienne, la loi qui se règle sur cinq données clouées ; M13b la marge souple quand C varie ; M14 la queue binomiale qui recule exponentiellement), 4 explorateurs (projection sur un plan de ℝ³, ACP sur un nuage de ℝ³, régression logistique en 1D, Lagrange et KKT), encadrés 🎞️ dans M13b, M14 (nouveaux) et M12a, M12b, M12c, M12d, M13a (étendus), 🧭 dans les sept fiches. Fait ensuite : le schéma d'idée *noyau, image, rang* (M12a) ; écarté : le GIF *vote de classifieurs* (M14, : frontières 14.5 et 14.13 de workbookIA ; remplacé par la queue binomiale du §1, le cadre « k parmi n » de la fiche), l'ACP sur un nuage **2D** (écartée : frontières 12.7 et 12.22 ; l'explorateur travaille en dimension 3, comme la fiche).

- **M12a** : GIF *changement de base* (v = (0, 6) immobile, la grille canonique qui devient celle de (b₁, b₂), les coordonnées (2, 2), le chemin 2 b₁ + 2 b₂) ; reste le schéma d'idée *noyau, image, rang*.
- **M12b** : GIF *Gram-Schmidt en 3D* (l'exemple du §3, caméra lente) ; explorateur *projection sur un plan de ℝ³* (le plan du §5, v à régler, p, la perpendiculaire, q₁ q₂ q₃, Pythagore dans le cadre).
- **M12c** : fait (tour du cercle, puissance) ; GIF *formes quadratiques* (λ₂ de 1 à −4, lignes de niveau et surface côte à côte).
- **M12d** : fait (SVD, rang faible) ; explorateur *ACP en 3D* (trois écarts-types et une orientation cachés, axes principaux retrouvés, plan (u₁, u₂), part gardée, erreur de reconstruction = λ₃, vue en coordonnées principales).
- **M13a** : fait (softmax, entropie) ; explorateur *régression logistique en 1D* (sigmoïde à ajuster, log-loss en barres, minimum par Newton, descente pas à pas, logit en droite, données séparables) ; GIF *vraisemblance gaussienne* (μ puis σ, le point sur les lignes de niveau de ℓ).
- **M13b** : explorateur *Lagrange* (x² + 3y² sous x + y = c, tangence, λ, égalité ou inégalité : actif / inactif) ; GIF *marge souple* (C de 0,02 à 50 sur les six exemples et un intrus, dual résolu par SLSQP).
- **M14** : GIF *queue binomiale* (B(n ; 0,25), n de 5 à 200, la queue au-delà de 0,4 n contre Chernoff et Hoeffding en échelle log).

### Tranche 6 · Parties IV et V (M16 à M22) — ✅ faite (session 80, suite)

**Fait** : 5 animations (M16 la composition d'affines geste après geste, matrice homogène à côté ; M18 le graphe du projectile parcouru en mode direct puis en mode inverse ; M19 Richardson pour trois pas, dont un au-delà du pas critique ; M20 les axes d'un tableau (3, 4, 5) allumés puis écrasés par `sum(axis=…)` ; M22 trois trajectoires xₜ₊₁ = A xₜ et leurs normes en échelle log), 4 explorateurs (jacobienne, Richardson, convolution 2D, récurrence linéaire du plan), encadrés 🎞️ dans M16, M17, M18, M20, M22 (nouveaux) et M19, M21 (étendus), 🧭 dans les sept fiches. Reliquats : le schéma d'idée *graphe de calcul* (M16, couvert en partie par le GIF de M18) ; l'explorateur *moment* (M19) est **écarté** : la méthode de la bille lourde est hors M19 (frontières 19.2 et ∂ 19.7.6 de workbookIA), remplacé par l'explorateur de Richardson (valeurs propres, pas, conditionnement).

- **M16** : GIF *composition d'affines* (la maison de la fiche, cisaillement, translation, homothétie, translation, H₁H₂ écrite à mesure) ; la fiche renvoie à *matrice 2 × 2* et *suites*.
- **M17** : explorateur *jacobienne* (polaires, aire-périmètre, normalisation, carré complexe, ondulation ; carré de côté δ, image exacte contre parallélogramme, colonnes de J, det J).
- **M18** : GIF *mode direct contre mode inverse* (le graphe du projectile de la fiche : tangentes dans un sens, adjoints dans l'autre, une passe contre trois).
- **M19** : GIF *Richardson pour trois pas* (0,25 ; 0,32 ; 0,35 sur les deux ressorts) ; explorateur *Richardson* (λ₁, λ₂, orientation, ω, facteurs 1 − ωλ, meilleur pas, pas critique, zigzag, divergence).
- **M20** : GIF *axes d'un tenseur* (voxels translucides, une tranche allumée à la fois, puis la plaque).
- **M21** : fait (glisser, lissage) ; explorateur *convolution 2D* (altitudes 12 × 12, noyau 3 × 3 éditable, presets, retournement, « same » / « valid », fenêtre au survol).
- **M22** : GIF *puissances d'une matrice* (ρ = √2, 1, 0,87) ; explorateur *récurrence linéaire* (trace et déterminant, valeurs propres dans le plan complexe, triangle de stabilité, directions propres, départ au clic).

### Tranche 7 · Parties VI et VII (M25a à MB8) — ✅ faite (session 80, suite)

**Fait** : 7 animations (M25a échantillonner par Cholesky, le nuage rond qui devient ellipse ; M25b l'EM sur 80 températures, pas E et pas M alternés, ℓ qui monte ; M26 l'itération de Bellman sur la boutique, l'erreur sous 0,85ᵏ ; M28 la montée projetée du drone, quatre coins ; MB3 trois horloges de périodes 12, 6 et 4 ; MB5 une récurrence linéaire gaussienne qui oublie son départ ; MB8 le score d'espérance nulle et l'information de Fisher), 5 explorateurs (gaussienne 2D et conditionnement, quatre écarts entre deux lois, PMI d'une table jointe, Nadaraya-Watson, Shapley à trois joueurs), encadrés 🎞️ dans M25a, M25b, M27, MB2, MB5, MB6, MB8 (nouveaux) et M26, M28, MB3 (étendus), 🧭 dans les dix fiches. L'explorateur des bandits (M11) a reçu Thompson ensuite. Décisions (règle de partage) : pas d'explorateur « attention : une requête, des clés » (B3.1 et B3.2 sont des frontières) : Nadaraya-Watson, qui est dans la fiche, le porte ; pas de PMI sur un corpus par fenêtre (B2.6) : la PMI d'une table jointe ; pas de bruitage d'image (MB5 travaille en 1D) ; pas de loi sur deux actions qui se déplace (∂ B8.7) : le score d'une gaussienne ; MB4 a reçu ensuite l'explorateur *fusion de classements* (§5) et renvoie au GIF de rang faible de M12d.

- **M25a** : explorateur *gaussienne 2D* (les retards du bus : σ₂, σ₃, ρ, ellipses, axes propres, la conditionnelle de x₃ sachant x₂, 600 tirages comptés) ; GIF *échantillonner par Cholesky*.
- **M25b** : GIF *EM sur un mélange* (80 températures du modèle de la station, départ large, ℓ monotone).
- **M26** : fait (oubli) ; GIF *itération de Bellman* (le graphe avec les valeurs courantes, les trois courbes, l'erreur en échelle log).
- **M27** : explorateur *distances entre deux lois* (huit valeurs, barres à tirer, KL dans les deux sens, JS, TV, W₁ en aire entre les répartitions, ε pour les cases vides).
- **M28** : fait (softmax) ; GIF *montée projetée* (le hangar, quatre départs, quatre coins).
- **MB2** : explorateur *PMI d'une table* (la pompe, cinq vues, −∞ hachuré, lissage α) ; **MB3** : GIF *horloges* et explorateur *Nadaraya-Watson* (le vélo, h de 0,3 à 20) ; **MB5** : GIF *récurrence gaussienne* ; **MB6** : explorateur *Shapley à trois joueurs* (le concert, six ordres, jeux tout faits) ; **MB8** : GIF *score et information de Fisher*.

### Transversal, à toute tranche

- ✅ **Glossaire visuel** (`annexes/glossaire_visuel.md`, généré par `tools/visuels/glossaire.py`) : trente notions, chacune avec un timbre SVG muet (`annexes/glossaire/`), une phrase, la fiche et le visuel ; fraîcheur vérifiée par le test.
- ✅ **La carte du chapitre** en tête de chaque fiche (générée). ✅ **Les schémas d'idée** qui ne se déduisent pas du syllabus (`tools/visuels/schemas.py`, SVG déterministes dans `figures/schema_*.svg`) : une machine dans une machine (R3 §7), le carré logique (R4 §2), un tableau lu trois fois (M03 §1), une matrice vue de quatre façons (M09a §1), noyau / image / rang (M12a §6), chacun sous une légende complète et, sauf M03 qui l'avait déjà, un 🧭.
- **Les cartes de notions** suivent le syllabus : `python tools/visuels/cartes.py` après tout changement de prérequis.
- **Format** : GIF sous 1,5 Mo, explorateurs sans dépendance, mêmes exemples que la fiche, légende complète, liste « À observer » : règles écrites dans `anim_kit.py`, `visuels/README.md` et vérifiées par `tests/infra/test_visuels.py` ; `tools/visuels/smoke.py` (playwright + Chrome, hors pytest) actionne tous les contrôles de chaque explorateur et rapporte les erreurs JavaScript : les 39 pages passent.

## 4. Ce qui n'a pas été fait, et pourquoi

- **Toucher aux exercices ou aux solutions.** Les ID, les réponses et les stubs sont figés (BIBLE, `CLAUDE.md`) ; les visuels ajoutent des exercices d'observation sans en retirer ni en renuméroter.
- **Des vidéos ou des pages web hébergées.** Le dépôt reste lisible hors ligne et sur Colab ; un GIF et une page HTML autonome suffisent, et se versionnent. Si l'apprenant active GitHub Pages sur le dépôt, les explorateurs deviennent des liens cliquables (`https://cemah2.github.io/workbookMaths/visuels/…`) sans rien changer aux fichiers.
- **Réordonner les chapitres.** L'ordre commun avec workbookIA est le contrat ; le plan thématique est un second chemin de lecture, pas un remplacement.
- **Les visuels écartés par la règle de partage** (BIBLE §8), parce qu'ils auraient rejoué une expérience ou un exercice de workbookIA : l'ACP d'un nuage 2D (12.7, 12.22), le jury de votants (14.5, 14.13), le degré d'un polynôme qui monte (∂ 9), le momentum (19.2, ∂ 19.7.6), l'attention à la main (B3.1, B3.2), la PMI d'un corpus par fenêtre (B2.6), une image bruitée (B5), une politique à deux actions (∂ B8.7). Chaque fois, l'outil est montré dans le cadre de la fiche de maths : la liste des remplacements est dans `docs/BIBLE.md` §24, session 80.

## 5. Bilan (fin de session 80)

54 animations, 40 explorateurs, 49 cartes de chapitre, 4 cartes de fils, 30 timbres du glossaire visuel, 5 schémas d'idée ; un encadré 🎞️ **Voir et manipuler** dans chaque fiche de cours et au moins un 🧭 **Image mentale** dans chacune ; `visuels/tour.ipynb` pour Colab ; tout est généré par des scripts, déterministe, et vérifié par `tests/infra/test_visuels.py` (fraîcheur, poids, autonomie, liens) et `tools/visuels/smoke.py` (les 40 pages réagissent à tous leurs contrôles sans erreur). Aucun ID, stub, exercice, notebook d'exercices ni bonne réponse n'a changé.
