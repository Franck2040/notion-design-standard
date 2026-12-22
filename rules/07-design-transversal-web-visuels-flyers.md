# 07 : Design transversal (Web, UI/UX, Graphisme, Affiches et Flyers)

Ce dépôt couvre l'organisation Notion **et** les principes visuels valables sur **tous** vos supports : pages web, interfaces applicatives, visuels carrousels, bannières, affiches et flyers.

Pour le guide complet dédié à la création web, lire le dépôt compagnon public :
**[Franck2040/regles-creation-web](https://github.com/Franck2040/regles-creation-web)** (`AGENTS.md` et `guides/01` à `11`).

## 1. Principes communs (Web, Notion, Graphisme, Flyers)

1. **Logique exacte du contenu AVANT le style** : arrêter d'abord les informations utiles, supprimer toute redondance et tout mélange de niveau taxonomique (ne jamais mélanger catégorie générale et exemple au même rang).
2. **Éliminer les tics "Design IA générique"** :
   - Interdiction des **pilules/pastilles très arrondies avec point coloré + texte** répétées partout sur la page.
   - Interdiction des palettes arc-en-ciel, lueurs néon gratuites, dégradés criards sans rapport avec l'identité et glassmorphism systématique.
   - Zéro emoji en substitut d'icône : **icônes vectorielles SVG natives** (ou monochrome Notion) uniquement.
   - Zéro tiret cadratin (`\u2014`) ni demi-cadratin (`\u2013`).
3. **Respiration et hiérarchie claire** :
   - Thème clair lisible par défaut avec marges libres autour de la zone centrale et espacement généreux entre sections pour éviter l'effet tassé.
   - Un seul point focal dominant par écran ou par affiche ; les éléments d'appui restent visuellement secondaires.
   - **Ne jamais figer une même couleur pour tous les projets** : adapter la palette, les polices et la composition à la cible de chaque nouveau projet.

## 2. Création Web et UI/UX

Appliquer en priorité la méthode détaillée dans **[Franck2040/regles-creation-web](https://github.com/Franck2040/regles-creation-web)** :

1. **Intention et parcours avant code** : formuler ce que le visiteur doit comprendre et faire dans les 5 premières secondes.
2. **Navigation prévisible et zéro fausse interactivité** : chaque bouton, onglet, filtre ou lien annoncé est réellement câblé et testé.
3. **Contraste et responsive natif** : vérifier Desktop (`1440px`) et Mobile (`390px`) avec **zéro débordement horizontal**, textes nets sans troncature et ordre de lecture logique sur petit écran.
4. **Données honnêtes** : pas de fausses statistiques, faux avis ou faux témoins pour remplir une grille.

## 3. Design graphique : Flyers, Affiches, Bannières et Carrousels

Que le rendu final soit produit en HTML/CSS, SVG, Photoshop ou **Canva** :

1. **Itérer vite en HTML/PNG haute définition (`@2x`) avant l'outil final** :
   - Maquetter et ajuster alignements, espacements et typographie en code HTML local (export PNG `@2x`, ex. `3168 x 792` pour une bannière `1584 x 396`) avant toute reconstruction lente dans un éditeur visuel type Canva.
   - Dans Canva, limiter le nombre de zones de texte séparées et placer les blocs avec précision au clavier via le panneau `Position`.
2. **Safe Zones obligatoires (Desktop + Mobile)** :
   - Sur toute bannière de profil ou affiche recadrée par une plateforme, superposer et contrôler visuellement les zones masquées (photo de profil, badge de statut, icônes d'édition en coin, recadrage mobile `390px`). Aucun texte clé ne doit passer sous une zone morte.
3. **Composition éditoriale d'un flyer, affiche ou carrousel produit** :
   - **1 sujet central plus grand ou plus haut** que ses vignettes d'accompagnement.
   - **Texte court, verbes concrets et zéro slogan vide** : nommer directement le produit/service et son bénéfice observable sans répéter en long texte ce que l'image montre déjà.
   - **Zéro prix incrusté** dans les visuels durables d'une fiche de vente (le prix reste sur la plateforme).
   - **Zéro mention superflue** (villes/étiquettes inutiles si elles n'apportent pas de décision).
4. **Contrôle de netteté réelle (`100 %` et miniature)** :
   - Vérifier la lisibilité à taille réelle (`100 %`) et en miniature réduite.
   - Après mise en ligne sur une plateforme, comparer les dimensions du fichier exporté et celles réellement affichées pour détecter toute compression floue.
