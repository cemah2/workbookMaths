# workbookMaths : les maths du machine learning, au rythme de workbookIA

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/cemah2/workbookMaths/blob/main/00_setup/demo.ipynb)

Un cahier d'exercices de mathématiques, en français, qui accompagne [workbookIA](https://github.com/cemah2/workbookIA) **pas à pas** : chaque chapitre de maths se fait juste avant le chapitre de workbookIA qui en a besoin, et porte son numéro (M12a à M12d avant le chapitre 12, MB3 avant le bonus B3). Il part d'un niveau **lycée lointain** (une remise à niveau R0 à R9, faite pendant le chapitre 0A de workbookIA) et va jusqu'aux mathématiques du machine learning : algèbre linéaire, calcul différentiel, probabilités, statistique, information, optimisation.

Il suit le livre **« Mathematics for Machine Learning »** de M. P. Deisenroth, A. A. Faisal et C. S. Ong (Cambridge University Press, 2020), dans l'ordre où workbookIA en a besoin, et reprend le format de workbookIA : fiches de cours, exercices papier, notebooks vérifiés automatiquement, indices, solutions, flashcards, et une librairie construite de tes mains (`mymath`).

> Le livre n'est pas inclus dans ce dépôt : son PDF est gratuit pour un usage personnel sur le site du livre, mais sa notice en interdit la redistribution. Les fiches et les exercices sont originaux ; ils renvoient aux sections sous la forme « (MML §4.5) ». Voir [Crédits et licences](#crédits-et-licences).

**État** : tout le parcours est publié : la remise à niveau (R0 à R9) et le test de positionnement, les parties I à VII, les examens blancs CP0 à CP6 et le projet de synthèse. Les durées sont dans [`docs/PARCOURS.md`](docs/PARCOURS.md), les sections de MML dans [`annexes/correspondances.md`](annexes/correspondances.md) ; le contrat complet (`docs/SYLLABUS.md`) est trop long pour que GitHub l'affiche : ouvre-le en local. Les chapitres se suivent dans l'ordre de travail ci-dessous.

## 🔀 Ordre de travail commun

La règle : **la remise à niveau (R0 à R9) pendant le chapitre 0A de workbookIA, puis, avant chaque chapitre k de workbookIA, les chapitres de maths qui portent son numéro.** L'examen blanc de maths d'une partie se fait juste avant le checkpoint de workbookIA de la même partie.

<!-- wbm:readme ordre -->
| Dans workbookIA | Fais d'abord, dans workbookMaths |
|---|---|
| 0A · Python, notebooks et outils *(en parallèle de la remise à niveau ; synchronisation : [PARCOURS](docs/PARCOURS.md#sync-0a))* | **R0** · Prise en main<br>**POS** · Test de positionnement<br>**R1** · Nombres et calcul<br>**R2** · Calcul littéral et équations<br>**R3** · Fonctions<br>**R4** · Logique, ensembles, Σ et Π<br>**R5** · Suites<br>**R6** · Exponentielle et logarithmes<br>**R7** · Limites et dérivation<br>**R8** · Probabilités de base<br>**R9** · Géométrie du plan, vecteurs et trigonométrie |
| 0B · Maths du lycée au ML | **CP0** · Bilan de remise à niveau |
| 1 · Introduction au machine learning et au deep learning | — (rien de nouveau) |
| 2 · Hasard et statistiques de base | **M02a** · Intégrales et densités<br>**M02b** · Variables aléatoires et lois usuelles<br>**M02c** · Échantillons et estimation |
| 3 · Probabilités et mesure de la qualité | **M03** · Probabilités conditionnelles |
| 4 · Règle de Bayes | **M04** · Bayes, vraisemblance et loi Beta |
| 5 · Courbes et surfaces | **M05a** · Dérivées, Taylor et calcul numérique<br>**M05b** · Fonctions de plusieurs variables et gradient |
| 6 · Théorie de l'information | **M06** · Théorie de l'information |
| CP1 · checkpoint de la partie I | **CP1** · Examen blanc de la partie I |
| 7 · Classification | **M07** · Vecteurs et géométrie de ℝⁿ |
| 8 · Entraînement et test | **M08** · Tests statistiques |
| 9 · Overfitting et underfitting | **M09a** · Matrices et systèmes linéaires<br>**M09b** · Moindres carrés et régularisation |
| 10 · Neurones | **M10** · Séparabilité linéaire et convexité |
| 11 · Apprentissage et raisonnement | **M11** · Logique, induction et inégalités de concentration |
| CP2 · checkpoint de la partie II | **CP2** · Examen blanc de la partie II |
| 12 · Préparation des données | **M12a** · Espaces vectoriels et applications linéaires<br>**M12b** · Orthogonalité et projections<br>**M12c** · Valeurs propres et matrices symétriques<br>**M12d** · SVD et analyse en composantes principales |
| 13 · Classifieurs | **M13a** · Vraisemblance et régression logistique<br>**M13b** · Optimisation sous contraintes et SVM |
| 14 · Ensembles | **M14** · Les maths des ensembles |
| 15 · scikit-learn | — (rien de nouveau) |
| CP3 · checkpoint de la partie III | **CP3** · Examen blanc de la partie III |
| 16 · Réseaux feed-forward | **M16** · Applications affines, graphes et variance d'un produit |
| 17 · Fonctions d'activation | **M17** · Jacobienne et règle de la chaîne |
| 18 · Rétropropagation | **M18** · Différentiation automatique et calcul matriciel |
| 19 · Optimiseurs | **M19** · Hessienne, conditionnement et convergence |
| 20 · Deep learning et premiers pas en PyTorch | **M20** · Tenseurs, axes et estimateurs pondérés |
| CP4 · checkpoint de la partie IV | **CP4** · Examen blanc de la partie IV |
| 21 · Réseaux convolutifs (CNN) | **M21** · Convolution, matrices de Toeplitz et équivariance |
| 22 · Réseaux récurrents (RNN, LSTM, GRU) | **M22** · Récurrences vectorielles, rayon spectral et normes de matrices |
| 23 · PyTorch en pratique 1 : du dataset au modèle sauvegardé | — (rien de nouveau) |
| 24 · PyTorch en pratique 2 : améliorer, chercher, CNN et RNN | — (rien de nouveau) |
| CP5 · checkpoint de la partie V | **CP5** · Examen blanc de la partie V |
| 25 · Autoencodeurs et VAE | **M25a** · Gaussienne multivariée, conditionnement et divergence KL<br>**M25b** · Variables latentes et ELBO |
| 26 · Apprentissage par renforcement | **M26** · Chaînes de Markov et équation de Bellman |
| 27 · Réseaux antagonistes génératifs (GAN) | **M27** · Jeux et distances entre lois |
| 28 · Applications créatives | **M28** · Matrice de Gram, montée sur l'entrée et lois tronquées |
| 29 · Datasets et préparation du projet final | — (rien de nouveau) |
| CP6 · checkpoint de la partie VI | **CP6** · Examen blanc de la partie VI |
| B1 · Transfer learning et modèles pré-entraînés | — (rien de nouveau) |
| B2 · Tokenisation et embeddings | **MB2** · Cooccurrences, PMI et embeddings |
| B3 · Attention et Transformers : un mini-GPT from scratch | **MB3** · Rotations, moyennes pondérées et softmax en ligne |
| B4 · LLM en pratique : Hugging Face, prompting, RAG et LoRA | **MB4** · Rang faible et recherche d'information |
| B5 · Modèles de diffusion : un DDPM minimal | **MB5** · Les maths de la diffusion |
| B6 · Explicabilité, équité et éthique | **MB6** · Shapley, intégrales de chemin et équité |
| B7 · Du notebook à la production | — (rien de nouveau) |
| B8 · RL moderne : DQN, gradient de politique, PPO et RLHF | **MB8** · Gradient de politique |
| PF · projet final | **PS** · Projet de synthèse |
<!-- wbm:end ordre -->

`python tools/start_chapter.py 12` prépare d'un coup tous les chapitres de maths à faire avant le chapitre 12 de workbookIA. Le contenu de chaque chapitre est dans sa fiche ; ses sections de MML sont dans [`annexes/correspondances.md`](annexes/correspondances.md), sa durée dans [`docs/PARCOURS.md`](docs/PARCOURS.md).

**Un second chemin de lecture**, indépendant de l'ordre du livre : [`docs/PARCOURS_THEMATIQUE.md`](docs/PARCOURS_THEMATIQUE.md) range les mêmes chapitres en quatre fils rouges (algèbre linéaire et géométrie, analyse et optimisation, probabilités et statistique, logique et information), avec une carte des dépendances par fil. Pour réviser un sujet d'un bloc, combler un trou, ou apprendre les maths pour elles-mêmes.

**Volume estimé** : 49 chapitres, environ 711 h pour le parcours complet (environ 517 h pour le parcours essentiel), projet de synthèse compris, à ajouter aux environ 920 h de workbookIA. Le test de positionnement peut retirer une partie de la remise à niveau. Pour le parcours essentiel, saute les exercices marqués « (complet) » dans ton tableau de bord (liste : [`docs/PARCOURS.md`](docs/PARCOURS.md#essentiel)).

## 🎞️ Visuels : animations, explorateurs interactifs, cartes

Les fiches ne sont plus seulement du texte et des figures fixes :

- **Des animations** (GIF, lues dans la fiche sur GitHub, dans JupyterLab ou VS Code) montrent les processus, sous la figure statique qu'elles prolongent : en partie 0, la droite numérique zoomée (R1), le carré de (a + b)² (R2), qⁿ selon la raison et le lissage (R5), les croissances comparées (R6), la dichotomie et la sécante qui pivote vers la tangente (R7), une loi simulée (R8), le cercle trigonométrique (R9) ; en partie I, les sommes de Riemann (M02a), Poisson selon λ et la binomiale selon n (M02b), la loi des grands nombres et le théorème central limite (M02c), Bayes en effectifs et la loi Beta qui se met à jour (M04), les pas de Newton et les polynômes de Taylor (M05a), le plan tangent et la descente de gradient (M05b), l'entropie d'une pièce et l'arbre d'un code préfixe (M06) ; en partie II, la grande dimension (M07), le test par permutation et le seuil entre deux cloches (M08), le pivot de Gauss (M09a), la projection des moindres carrés en 3D (M09b), l'enveloppe convexe (M10), la bande de Hoeffding (M11) ; en partie III, le changement de base (M12a), Gram-Schmidt en 3D (M12b), un vecteur propre qui s'aligne, la méthode de la puissance et une forme quadratique qui devient une selle (M12c), la SVD en trois temps et l'image reconstruite rang après rang (M12d), la vraisemblance gaussienne (M13a), la marge souple selon C (M13b), la queue binomiale (M14) ; en parties IV et V, la composition d'affines (M16), le graphe parcouru en mode direct puis inverse (M18), Richardson pour trois pas (M19), les axes d'un tenseur (M20), la convolution qui glisse (M21), les puissances d'une matrice (M22) ; en parties VI et VII, l'échantillonnage par Cholesky (M25a), l'EM sur un mélange (M25b), la chaîne de Markov qui oublie son départ et l'itération de Bellman (M26), la montée projetée (M28), les horloges d'une variable cyclique (MB3), une récurrence gaussienne qui oublie son départ (MB5), le score d'espérance nulle (MB8). Le catalogue complet : [`visuels/README.md`](visuels/README.md).
- **Des explorateurs interactifs** dans [`visuels/`](visuels/) : une page HTML autonome chacun (aucune connexion, aucune bibliothèque), avec des curseurs et une liste « À observer » qui est un exercice. Balance d'une équation, ordres de grandeur, transformations de courbes, Σ pas à pas, suites, échelle logarithmique, arbre de probabilités, dérivée, produit scalaire, densité et fonction de répartition, galerie de lois, TCL, bootstrap, tableau de contingence, Bayes-Beta, choix du pas h, dérivée directionnelle, descente de gradient, entropie et KL, k-means, matrice 2 × 2, moindres carrés, séparabilité et marge, bandits, projection sur un plan, ACP en 3D, régression logistique en 1D, Lagrange, jacobienne, Richardson, convolution (1D et 2D), récurrence linéaire, gaussienne 2D, écarts entre deux lois, PMI, Nadaraya-Watson, fusion de classements, Shapley, softmax. **Comment les ouvrir** : double-clic sur le fichier depuis ta copie du dépôt (sur GitHub, le lien n'affiche que le code), ou dans n'importe quel notebook, Colab compris : `wbm.visuel("descente_gradient")` (`wbm.visuels.liste()` donne les noms) ; sur Colab, [`visuels/tour.ipynb`](visuels/tour.ipynb) les ouvre tous, dans l'ordre du parcours.
- **Des cartes de notions** ([`visuels/cartes/`](visuels/cartes/)), générées depuis les prérequis du syllabus, commentées dans [`docs/PARCOURS_THEMATIQUE.md`](docs/PARCOURS_THEMATIQUE.md), et **une carte en tête de chaque fiche** (ce que le chapitre réutilise, ses sections, où il resservira).

- **Un glossaire visuel** ([`annexes/glossaire_visuel.md`](annexes/glossaire_visuel.md)) : trente notions du parcours, chacune avec un dessin de la taille d'un timbre, une phrase, la fiche et le visuel ; à relire d'un coup d'œil avant un examen blanc.

Chaque fiche commence par un encadré 🎞️ **Voir et manipuler** qui dit quoi ouvrir et quand ; les notions-clés ont un encadré 🧭 **Image mentale**. L'index complet : [`visuels/README.md`](visuels/README.md) ; le diagnostic et la suite du programme : [`docs/AMELIORATION.md`](docs/AMELIORATION.md).

## 🚀 Démarrage rapide sur Google Colab

1. Clique sur le badge **Open in Colab** ci-dessus (notebook `00_setup/demo.ipynb`).
2. Lance la première cellule (**setup**) et autorise l'accès à Google Drive. Le dépôt est cloné dans `Mon Drive/workbookMaths` ; aux ouvertures suivantes, la même cellule fait un `git pull`.
3. Menu **Exécution → Tout exécuter** : tout doit aller jusqu'au bout.

Guide détaillé : [`00_setup/COLAB.md`](00_setup/COLAB.md).

## 💻 Démarrage en local

Si workbookIA est déjà installé, son environnement suffit (les deux dépôts partagent les mêmes versions) : [`00_setup/INSTALL_LOCAL.md`](00_setup/INSTALL_LOCAL.md), cas A. Sinon, en résumé (Linux/macOS, Python 3.13) :

```bash
git clone https://github.com/cemah2/workbookMaths.git
cd workbookMaths
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
python 00_setup/check_env.py          # tout doit être ✅ (un ⚠️ normal : mymath pas encore créé)
python tools/start_chapter.py --init  # crée ta librairie mon_travail/mymath et tes fichiers de suivi
jupyter lab                           # ouvre 00_setup/demo.ipynb
```

## 🔁 Routine pour chaque chapitre

1. `python tools/start_chapter.py R3` (ou `12` pour tous les chapitres de maths d'un chapitre de workbookIA) : copie le notebook, ta feuille de réponses `06_mes_reponses.md` et les squelettes `mymath` dans `mon_travail/`, sans jamais écraser ton travail.
2. Ouvre la fiche (`01_fiche.md`) **sur GitHub** (<https://github.com/cemah2/workbookMaths/tree/main/chapitres>), qui affiche les formules et les figures, et suis son **ordre conseillé** : à partir du chapitre M02a, un bloc de MML, la partie de la fiche qui lui correspond, puis les quiz 🧠 et les exercices papier ✏️ et ∂ de ce bloc. La remise à niveau n'a pas de livre : la fiche est le cours. Dans Colab ou dans Drive, un fichier `.md` s'ouvre en texte brut. Dans l'aperçu Markdown de JupyterLab ou de VS Code, les formules s'affichent, sauf les matrices, écrites pour GitHub (```` ```math ```` et `` $`…`$ ``) : elles y restent en code TeX.
3. Écris tes réponses papier dans `mon_travail/<chapitre>/06_mes_reponses.md`, et vérifie les calculs dans la partie 0 du notebook : `wbm.check` dit si ta réponse est juste (un nombre, une fraction, une expression, un intervalle) sans la révéler.
4. Notebook : à chaque 🔮, écris ta prédiction **avant** d'exécuter ; puis `python -m pytest tests/test_<chapitre>_<module>.py -q` compare tes fonctions `mymath` à NumPy, SciPy ou SymPy.
5. Corrige avec les indices (`04_indices.md`) puis les solutions, importe les flashcards dans Anki (`python tools/export_flashcards.py --chapter R3`).
6. Note ta séance dans `mon_travail/suivi/journal.md` et coche tes exercices dans `mon_travail/suivi/tableau_de_bord.md`. Puis passe au chapitre de workbookIA.
7. Bloqué, besoin d'une correction ou d'un retour sur les durées : les demandes à faire à Claude sont dans [`docs/METHODE.md`](docs/METHODE.md) §2 (tuteur, correction de ton travail, retour d'étude).

## 🗂️ Structure du dépôt

```
workbookMaths/
├── 00_setup/          installation (Colab, local), check_env.py, notebook de démonstration
├── positionnement/    test de positionnement : ce que tu peux sauter dans la remise à niveau
├── chapitres/         un dossier par chapitre (r0_… à r9_…, m02a_… à m28_…, mb2_… à mb8_…) :
│                      01_fiche, 02_exercices, 03_notebook, 04_indices, 05_solutions (.md et .ipynb exécuté),
│                      06_mes_reponses, flashcards.csv, figures/ (PNG et animations GIF)
├── checkpoints/       partie_0 … partie_6 : examen blanc (sujet, notebook, corrigé, copie) et synthèse
├── projets/           le projet de synthèse
├── annexes/           glossaire FR ↔ EN, glossaire visuel (30 timbres), symboles, formulaire, erreurs fréquentes, correspondances, cheatsheets, Anki, ressources
├── visuels/           explorateurs interactifs (HTML autonomes), cartes de notions (SVG) ; index : visuels/README.md
├── src/wbm/           outils : setup, wbm.check (nombres, fractions, expressions, intervalles), chapitres, graphiques
├── templates/mymath_stubs/   squelettes de mymath (figés, MANIFEST.json)
├── solutions/mymath_ref/     implémentation de référence de mymath
├── tests/             tests de mymath et de l'outillage (tests/infra/)
├── data/              données légères versionnées et leurs fiches (data/cards/)
├── docs/              BIBLE.md (la spécification), METHODE.md (travailler avec Claude), SYLLABUS.md et PARCOURS.md (générés),
│                      PARCOURS_THEMATIQUE.md (les quatre fils rouges), AMELIORATION.md (audit pédagogique et feuille de route)
├── suivi/             PROGRESS.md (génération), remediation.md (exercices après une correction), modèles de ton tableau de bord, journal, auto-évaluation
├── tools/             scripts (voir Outils) ; tools/chapters/ : un script de construction par chapitre
└── mon_travail/       TON espace : copies des notebooks, ta librairie mymath, ton suivi (Claude n'y écrit jamais)
```

## 🧰 Outils

| Commande | Rôle |
|---|---|
| `python 00_setup/check_env.py` | vérifie ton installation |
| `python tools/start_chapter.py R3` | démarre un chapitre ; `12` : tous les chapitres de maths avant le ch. 12 de workbookIA ; `CP1` : un examen blanc ; `POS` : le test de positionnement ; `PS` : le projet de synthèse ; `--init` : crée `mon_travail/mymath` et ton suivi |
| `python -m pytest tests/ -q -m mymath` | teste toute ta librairie (`--impl=ref` : la référence) |
| `python tools/export_flashcards.py` | fusionne les flashcards en un deck Anki (`--chapter M12c` : un chapitre ; `--apkg` : un paquet `.apkg`, avec genanki) |
| `python tools/run_all_notebooks.py` | outil de génération : exécute les notebooks du dépôt (jamais tes copies de `mon_travail/`) |
| `python tools/chapters/anim_all.py` | outil de génération : régénère les animations GIF des fiches (`anim_<id>.py` pour un chapitre) |
| `python tools/visuels/cartes.py` | outil de génération : régénère les cartes de notions et les tables de `docs/PARCOURS_THEMATIQUE.md` ; `tools/visuels/index.py` : l'index `visuels/README.md` ; `tools/visuels/glossaire.py` : le glossaire visuel |
| `python tools/build_answers.py` | outil de génération : construit `src/wbm/answers.json` à partir des notebooks de solutions exécutés |

## ⭐ Règles d'or

1. **Calcule à la main d'abord.** Le notebook vérifie ton calcul ; il ne le remplace pas.
2. **Règle des 15 minutes** : bloqué 15 min → indice 1 ; encore 5 min → indice 2, puis l'indice 3.
3. **Prédis avant d'exécuter** (🔮) : écris ton hypothèse, puis compare.
4. **Travaille uniquement dans `mon_travail/`** : les autres dossiers sont mis à jour par `git pull`.
5. **Un chapitre de maths, puis le chapitre de workbookIA qu'il prépare** : c'est là que la notion prend tout son sens.
6. **Révise tes flashcards chaque jour**, même 10 minutes (deux decks : workbookIA et workbookMaths).

## Versions

Python 3.13 et les versions préinstallées sur Colab ; pour les paquets communs, exactement celles de workbookIA (un seul environnement pour les deux dépôts) : [`requirements.txt`](requirements.txt) (le tableau et sa justification sont dans `docs/BIBLE.md` §22). Pas de PyTorch.

## Crédits et licences

- **Le livre** : M. P. Deisenroth, A. A. Faisal et C. S. Ong, *Mathematics for Machine Learning*, Cambridge University Press, 2020. Son PDF est gratuit pour un usage personnel ; sa notice interdit la redistribution, la revente et les œuvres dérivées. Le dépôt n'en recopie aucun passage et ne contient jamais le PDF.
- **Ressources libres citées par les fiches** : la liste vérifiée, avec leurs licences, est dans [`annexes/ressources.md`](annexes/ressources.md).
- **L'outillage** (`wbm`, les scripts de `tools/`, les tests d'infrastructure) est adapté de celui de workbookIA, du même auteur.
- **Les bibliothèques** : NumPy, SciPy, SymPy, matplotlib, pandas, scikit-learn, pytest et genanki (facultatif), chacune sous sa propre licence.
