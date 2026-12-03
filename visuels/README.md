# Visuels : explorateurs interactifs, animations et cartes

*Index généré par `python tools/visuels/index.py` : ne pas modifier à la main. Le mode d'emploi est dans le README du dépôt (section « Visuels ») et le plan thématique dans [`docs/PARCOURS_THEMATIQUE.md`](../docs/PARCOURS_THEMATIQUE.md).*

## Explorateurs interactifs

Un fichier HTML autonome chacun (aucune connexion, aucune bibliothèque) : **double-clique** dessus, ou dans un notebook `wbm.visuel("nom")`. Chaque page finit par une liste « À observer » : fais-la crayon en main, c'est un exercice.

| Visuel | Ce qu'on manipule | Chapitres |
|---|---|---|
| [`derivee.html`](derivee.html) · **La dérivée : de la sécante à la tangente** | une sécante qui pivote quand h → 0 ; la courbe de f' se construit en déplaçant le point | [R7](../chapitres/r7_limites_derivation/01_fiche.md), [M05a](../chapitres/m05a_derivees_taylor/01_fiche.md) |
| [`produit_scalaire.html`](produit_scalaire.html) · **Produit scalaire, angle et projection** | deux vecteurs à faire glisser : signe, angle, projection, demi-plan d'un classifieur | [R9](../chapitres/r9_geometrie_vecteurs/01_fiche.md), [M07](../chapitres/m07_vecteurs_rn/01_fiche.md), [M12b](../chapitres/m12b_orthogonalite/01_fiche.md) |
| [`tcl.html`](tcl.html) · **Loi des grands nombres et théorème central limite** | la loi d'un tirage au choix, l'histogramme des moyennes de n tirages et la cloche annoncée | [M02c](../chapitres/m02c_echantillons_estimation/01_fiche.md), [R8](../chapitres/r8_probabilites/01_fiche.md), [M08](../chapitres/m08_tests/01_fiche.md) |
| [`bayes_beta.html`](bayes_beta.html) · **Bayes et la loi Beta : une croyance qui se met à jour** | a priori Beta(a, b), tirages un par un, a posteriori, intervalle de crédibilité | [M04](../chapitres/m04_bayes_beta/01_fiche.md), [M13a](../chapitres/m13a_vraisemblance_logistique/01_fiche.md), [M11](../chapitres/m11_logique_concentration/01_fiche.md) |
| [`descente_gradient.html`](descente_gradient.html) · **Descente de gradient : un pas contre la pente** | lignes de niveau, point de départ au clic, pas η, oscillation et divergence | [M05b](../chapitres/m05b_gradient/01_fiche.md), [M19](../chapitres/m19_hessienne_convergence/01_fiche.md) |
| [`entropie.html`](entropie.html) · **Entropie, cross-entropy et divergence KL** | deux lois p et q à régler : coût en bits de chaque issue, H(p), H(p, q), KL(p‖q) ≥ 0 | [M06](../chapitres/m06_information/01_fiche.md), [M13a](../chapitres/m13a_vraisemblance_logistique/01_fiche.md), [M25a](../chapitres/m25a_gaussienne/01_fiche.md) |
| [`matrice_2x2.html`](matrice_2x2.html) · **Une matrice 2 × 2 vue comme une transformation du plan** | colonnes à faire glisser : quadrillage, déterminant, cercle → ellipse, droites propres | [M09a](../chapitres/m09a_matrices/01_fiche.md), [M12a](../chapitres/m12a_espaces_vectoriels/01_fiche.md), [M12c](../chapitres/m12c_valeurs_propres/01_fiche.md), [M12d](../chapitres/m12d_svd_acp/01_fiche.md) |
| [`convolution.html`](convolution.html) · **Convolution 1D : glisser, multiplier, sommer** | un signal à redessiner, des noyaux tout faits, la fenêtre qui glisse, « same » et retournement | [M21](../chapitres/m21_convolution/01_fiche.md), [R5](../chapitres/r5_suites/01_fiche.md), [M02b](../chapitres/m02b_variables_aleatoires/01_fiche.md) |
| [`softmax.html`](softmax.html) · **Softmax et température** | cinq scores, la température, l'invariance par translation, top-k et top-p | [M13a](../chapitres/m13a_vraisemblance_logistique/01_fiche.md), [M28](../chapitres/m28_gram_echantillonnage/01_fiche.md), [MB3](../chapitres/mb3_rotations_attention/01_fiche.md) |

## Animations des fiches

Des GIF que GitHub, JupyterLab et VS Code jouent dans la fiche. Scripts : `tools/chapters/anim_<id>.py` (`python tools/chapters/anim_all.py` les régénère tous).

| Chapitre | Animation | Ce qu'elle montre |
|---|---|---|
| [R7](../chapitres/r7_limites_derivation/01_fiche.md) | [`secante_tangente.gif`](../chapitres/r7_limites_derivation/figures/secante_tangente.gif) | Animation : la sécante issue de (3 ; 3) pivote à mesure que h décroît de 1,5 à 0,02 ; à droite, la pente de la sécante, 4 + h, descend vers f′(3) = 4 |
| [M02c](../chapitres/m02c_echantillons_estimation/01_fiche.md) | [`lgn_trajectoires.gif`](../chapitres/m02c_echantillons_estimation/figures/lgn_trajectoires.gif) | Animation : la moyenne des n premiers lancers d'un dé pour cinq séries de lancers, n de 3 à 600 en échelle logarithmique ; les cinq courbes, très dispersées au début, se rapprochent toutes de 3,5 |
| [M02c](../chapitres/m02c_echantillons_estimation/01_fiche.md) | [`tcl_n.gif`](../chapitres/m02c_echantillons_estimation/figures/tcl_n.gif) | Animation : pour la même loi très asymétrique, l'histogramme des moyennes de n tirages et la loi normale N(1, 9/n), n passant de 1 à 200 : l'histogramme se resserre et prend la forme de la cloche |
| [M04](../chapitres/m04_bayes_beta/01_fiche.md) | [`beta_mise_a_jour.gif`](../chapitres/m04_bayes_beta/figures/beta_mise_a_jour.gif) | Animation : à partir de l'a priori Beta(2, 8), l'a posteriori sur le taux d'échec de l'imprimante après 0, 1, 2, …, 48 impressions ; chaque échec pousse la courbe vers la droite, chaque réussite vers la gauche, et la courbe se resserre ; sous l'axe, les impressions dans l'ordre, vertes ou rouges |
| [M05a](../chapitres/m05a_derivees_taylor/01_fiche.md) | [`newton_pas.gif`](../chapitres/m05a_derivees_taylor/figures/newton_pas.gif) | Animation : les trois premiers pas de Newton sur eˣ − 3 depuis x₀ = 2, une tangente à la fois ; à droite, l'erreur |xₖ − ln 3| en échelle logarithmique, qui s'écrase : 0,9 ; 0,3 ; 0,04 ; 0,0009 ; 4 × 10⁻⁷ |
| [M05a](../chapitres/m05a_derivees_taylor/01_fiche.md) | [`taylor_ordres.gif`](../chapitres/m05a_derivees_taylor/figures/taylor_ordres.gif) | Animation : les polynômes de Taylor de cos en 0, d'ordre 0, 2, 4, …, 14, chacun collé à la courbe plus loin que le précédent, puis décrochant |
| [M05b](../chapitres/m05b_gradient/01_fiche.md) | [`descente_pas.gif`](../chapitres/m05b_gradient/figures/descente_pas.gif) | Animation : quatorze pas de descente sur (x − 3)² + 2(y + 1)² depuis (0, 0), côte à côte pour η = 0,1 (un chemin régulier) et η = 0,45 (un zigzag de part et d'autre de la vallée) ; à droite, f baisse à chaque pas dans les deux cas |
| [M12c](../chapitres/m12c_valeurs_propres/01_fiche.md) | [`puissance_iteree.gif`](../chapitres/m12c_valeurs_propres/figures/puissance_iteree.gif) | Animation : la méthode de la puissance sur A depuis (1, 0) ; à chaque pas, la flèche A xₖ, longue, puis sa version ramenée sur le cercle, xₖ₊₁ ; l'angle avec v₁ passe de 56° à 0,0° en huit pas |
| [M12c](../chapitres/m12c_valeurs_propres/01_fiche.md) | [`vecteurs_propres_tour.gif`](../chapitres/m12c_valeurs_propres/figures/vecteurs_propres_tour.gif) | Animation : un vecteur unitaire x fait un demi-tour, et la flèche A x tourne avec lui à sa propre allure ; deux fois, les deux flèches s'alignent : x est alors un vecteur propre, A x = 4 x dans la direction (2, 3), A x = −x dans la direction (1, −1) |
| [M12d](../chapitres/m12d_svd_acp/01_fiche.md) | [`rang_faible_k.gif`](../chapitres/m12d_svd_acp/figures/rang_faible_k.gif) | Animation : la même image reconstruite avec k = 1, 2, 3, …, 40 valeurs singulières ; l'image se précise, le nombre de valeurs stockées reste petit (9 % de l'image pour k = 6), et la part d'énergie gardée grimpe vers 1 sur la courbe de droite |
| [M12d](../chapitres/m12d_svd_acp/01_fiche.md) | [`svd_cercle.gif`](../chapitres/m12d_svd_acp/figures/svd_cercle.gif) | Animation : pour M = (2 1 ; 0,5 1,5), le cercle unité est d'abord tourné par Vᵀ (v₁ et v₂ viennent sur e₁ et e₂), puis étiré par Σ le long des axes (de s₁ ≈ 2,56 et s₂ ≈ 0,98), puis tourné par U : il arrive sur l'ellipse M(cercle), en pointillés depuis le début |
| [M21](../chapitres/m21_convolution/01_fiche.md) | [`glisser_anim.gif`](../chapitres/m21_convolution/figures/glisser_anim.gif) | Animation : sur le signal (2, 5, −1, 3, 0, 4) et le noyau (3, 1, −2), la fenêtre se pose, les trois produits s'écrivent, leur somme remplit une case de la sortie, puis la fenêtre glisse d'une case : 13, 8, 0, 1 |
| [M21](../chapitres/m21_convolution/01_fiche.md) | [`lissage_anim.gif`](../chapitres/m21_convolution/figures/lissage_anim.gif) | Animation : un signal bruité de 60 valeurs et une fenêtre de 7 valeurs qui glisse ; la moyenne de la fenêtre se dessine au fur et à mesure, une courbe lisse qui suit la tendance du signal |
| [M26](../chapitres/m26_markov_bellman/01_fiche.md) | [`markov_oubli.gif`](../chapitres/m26_markov_bellman/figures/markov_oubli.gif) | Animation : la loi μₙ de la boutique (0, 1 ou 2 articles) après n semaines, depuis une étagère vide et depuis une étagère pleine, en barres, avec la loi stationnaire π en pointillés ; les deux jeux de barres rejoignent π en une dizaine de pas ; à droite, le graphe des transitions |

## Cartes de notions

Générées par `python tools/visuels/cartes.py` depuis les prérequis du syllabus ; commentées dans [`docs/PARCOURS_THEMATIQUE.md`](../docs/PARCOURS_THEMATIQUE.md).

- [`cartes/carte_globale.svg`](cartes/carte_globale.svg) : les quatre fils rouges et leurs ponts ;
- [`cartes/fil_algebre.svg`](cartes/fil_algebre.svg) : le fil, avec la notion sur chaque flèche ;
- [`cartes/fil_analyse.svg`](cartes/fil_analyse.svg) : le fil, avec la notion sur chaque flèche ;
- [`cartes/fil_info.svg`](cartes/fil_info.svg) : le fil, avec la notion sur chaque flèche ;
- [`cartes/fil_proba.svg`](cartes/fil_proba.svg) : le fil, avec la notion sur chaque flèche.
