# 02 : Patron officiel Cockpit, Sidebar et zéro scroll infini

Ce document fixe la structure d'écran la plus efficace dans Notion pour combiner **vitesse de travail**, **calme visuel** et **absence de défilement pénible**.

## 1. Patron maître de la page d'accueil (`Cockpit`)

Diviser la page d'accueil (`Pleine largeur / Full width` activée) en **2 colonnes asymétriques** :
- **Colonne gauche (~22 à 25 %) : La Sidebar**
- **Colonne droite (~75 à 78 %) : La Zone principale**

Voir le schéma visuel dans [assets/cockpit-sidebar.svg](../assets/cockpit-sidebar.svg).

```text
+-----------------------+-------------------------------------------------------+
| SIDEBAR (~22-25 %)    | ZONE PRINCIPALE (~75-78 %)                            |
|                       |                                                       |
| [Icone] Nom du studio | 1. FOCUS IMMEDIAT (Aujourd'hui / Retards / Actifs)    |
|                       |    Onglets prets : [Aujourd'hui] [Cette semaine]      |
| ACTIONS RAPIDES       |                    [Par projet] [Calendrier]        |
| [+ Tache]  (button)   |    5 a 8 lignes max visibles sans scroll infini       |
| [+ Projet] (button)   |                                                       |
| [+ Note]   (button)   | 2. PROJETS EN COURS                                   |
|                       |    Onglets : [Galerie actifs] [Planning Gantt]        |
| SECTIONS (pop-up)     |    Galerie propre par lignes ou groupes verticaux     |
| [Taches]   (button)   |                                                       |
| [Projets]  (button)   | 3. BILAN RAPIDE OU SECONDAIRE (en bas / onglet dedie) |
| [Clients]  (button)   |    Ex. : Factures a encaisser, Elements termines      |
| [Finances] (button)   |                                                       |
| [Notes]    (button)   +-------------------------------------------------------+
|                       |
| RACCOURCIS            |   (En tout bas de page, toggle replie)                |
| Aide / Guide          |   > Archives & Sources (bases maitre + sous-pages)    |
+-----------------------+-------------------------------------------------------+
```

### Pourquoi cette architecture fonctionne

1. **Pas de bannière géante sur l'accueil** : l'utilisateur voit immédiatement ses boutons d'action et ses tâches dès l'ouverture sans scroller deux écrans vers le bas.
2. **Navigation calme en pop-up (`Aperçu centré`)** : sur la Sidebar, utiliser de vrais blocs `/button` réglés sur **`Ouvrir une page -> Aperçu centré`** (URL `?pm=c`) qui ouvrent les sous-pages (rangées dans `Archives & Sources`) par-dessus le Cockpit. L'utilisateur consulte, modifie, appuie sur `Échap` et retrouve son Cockpit intact sans charger 15 fenêtres successives (il peut toujours agrandir en pleine page via le bouton d'expansion en haut à gauche du pop-up).
3. **Zéro flèche de raccourci sur les menus** : ne pas aligner des mentions `@Page` qui ajoutent une flèche diagonale sur chaque ligne. Utiliser soit des blocs `/button` natifs icônés, soit de vraies sous-pages/bases directes (`inline="false"`).
4. **Zéro faux bouton callout** : ne jamais empiler des encadrés gris avec un lien texte à la place de vrais boutons `/button`.

## 2. Règles strictes contre le scroll infini

Le défilement infini (vertical ou horizontal) détruit la lisibilité d'un espace Notion. Appliquer ces 5 règles à chaque vue :

1. **Limiter les lignes visibles sur l'accueil (`LOAD LIMIT`)** : régler les vues d'accueil sur `10 pages` maximum (idéalement 5 à 8 fiches actives).
2. **Utiliser les onglets d'une même vue liée** plutôt que d'empiler 4 tableaux les uns sous les autres :
   - Tâches : `[Aujourd'hui]` `[Cette semaine]` `[Par projet]` `[Calendrier]` `[Terminées]`
   - Projets : `[Actifs]` `[Planning Gantt]` `[Calendrier]` `[Terminés]`
   - Finances : `[À encaisser]` `[Payées]` `[Dépenses]`
3. **Séparer l'Actif en haut et le Terminé en bas** : ne jamais mélanger 40 tâches archivées dans la vue d'action du jour.
4. **Remplacer les Kanbans trop larges par des Galeries groupées verticalement** : un Kanban (`Board`) à 5 ou 6 colonnes oblige à scroller horizontalement sur ordinateur. Sur les bases à nombreuses étapes, préférer une vue **Galerie groupée verticalement** (`GROUP BY` Statut ou Projet) avec **`HIDE EMPTY` activé** et le groupe vide (`Sans Statut`) masqué.
5. **Calibrer les largeurs des tableaux (`WIDTH`)** : vérifier à `1440px` qu'aucun tableau ne force un ascenseur horizontal inutile en masquant les colonnes secondaires sur les vues de synthèse.

## 3. Règle absolue des sous-pages : Pleine largeur 100 %

- **Ne jamais dupliquer la Sidebar du Cockpit sur les sous-pages.** Coller une sidebar de 25 % à gauche d'une sous-page écrase les tableaux et réduit les galeries à 1 seule colonne en pop-up.
- Sur chaque sous-page (`Tâches`, `Projets`, `Clients`, `Finances`, `Ressources`), placer uniquement en haut une **barre de navigation 2 colonnes ultra compacte** composée de deux vrais `/button` icônés :
  - À gauche : **`Retour à l'accueil`** (icône flèche gauche -> ouvre le Cockpit)
  - À droite : **`+ Nouveau [objet]`** (icône plus -> crée la fiche et l'ouvre en `Aperçu centré`)

## 4. Ordre et lisibilité sur Mobile (`390px`)

Notion empile automatiquement la colonne de gauche au-dessus de la colonne de droite sur téléphone. Conséquence directe :
- Mettre en tout début de colonne gauche uniquement **l'essentiel mobile** (`Actions rapides` compactes + accès rapide aux sections). Si la sidebar contient 12 blocs décoratifs ou une grande horloge, l'utilisateur mobile devra scroller 3 écrans avant de voir sa première tâche.
- Dans la zone droite, afficher la liste **`Aujourd'hui`** (vue `List` compacte) **en premier onglet** avant le `Calendrier` ou le `Planning Gantt`, car une liste se lit instantanément sur téléphone alors qu'un Gantt s'explore surtout sur grand écran.
- Toujours tester sur une largeur `390px` pour vérifier l'absence de troncature des boutons (`+ PRO...` interdit) et la lisibilité directe.
