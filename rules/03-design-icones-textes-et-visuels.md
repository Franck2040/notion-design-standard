# 03 : Design Notion, icônes natives, zéro emoji et zéro tiret cadratin

Un bon design Notion ressemble à un logiciel épuré, calme et lisible, jamais à une décoration bruyante.

## 1. Palette sobre et sémantique

- **Fond par défaut** : clair et reposant (`#FFFFFF` / papier chaud ou gris léger `#F7F7F5` / `#F4F5F4`), compatible aussi avec le mode sombre natif de Notion.
- **Une seule couleur d'accent monochrome principale** : toutes les icônes natives de navigation et d'actions partagent la même teinte d'accent du projet (ex. vert forêt, bleu ardoise, rose doux ou neutre anthracite).
- **Couleur d'alerte réservée aux alertes** : garder le rouge uniquement pour les vrais états critiques (`En retard`, `Impayé`, `Urgent`), et le vert discret pour les validations (`Payé`, `Validé`, `Actif`).
- **Pas de rendu "sapin de Noël"** : interdiction d'utiliser 6 couleurs fluo différentes pour les tags ou les encadrés sur une même page. Laisser des zones blanches pour que le regard respire.

## 2. Zéro emoji : table officielle des icônes natives Notion

Dans les titres de pages, les boutons `/button`, les sections, les onglets de vues et les propriétés, **ne jamais insérer d'emoji texte**. Utiliser exclusivement les **icônes natives Notion** (icônes vectorielles monochromes / Lucide intégrées à Notion).

| Fonction dans l'interface | Icône native Notion à choisir | À ne jamais faire |
| :--- | :--- | :--- |
| Accueil / Cockpit | `home` (maison) | Emoji maison ou étoile devant le titre |
| Retour à l'accueil | `arrow-left` (flèche gauche) | Emoji flèche ou mot seul sans icône |
| Ajouter / Créer (`/button`) | `plus` (plus) | Emoji étincelle ou texte brut sans action |
| Tâches / À faire | `check-circle` ou `list-checks` | Emoji coche verte |
| Projets | `folder` ou `layers` | Emoji fusée ou dossier jaune |
| Calendrier / Planning | `calendar` ou `gantt-chart` | Emoji calendrier papier |
| Clients / CRM | `users` ou `user-check` | Emoji poignée de main ou buste |
| Finances / Factures | `receipt` ou `wallet` | Emoji billet ou sac d'argent |
| Notes / Idées / Inbox | `inbox` ou `notebook-pen` | Emoji ampoule ou bloc-notes |
| Ressources / Modèles | `book-open` ou `library` | Emoji pile de livres |
| Réglages / Config | `settings` (engrenage) | Emoji outil |
| Archives | `archive` (boîte d'archive) | Emoji carton |
| Supprimer / Nettoyer | `trash-2` (corbeille) | Emoji croix rouge |

## 3. Règles strictes de texte et typographie

1. **Zéro tiret cadratin (`\u2014`) et zéro demi-cadratin (`\u2013`)** :
   - Interdiction totale dans les titres de pages, noms de boutons, propriétés, textes d'aide et données de démo.
   - Remplacer par `:`, `·`, `|` ou des parenthèses.
   - Correct : `Factures : À encaisser`, `Portail Client · Exemple Studio`, `V1 (Brouillon)`.
2. **Micro-copy courte et précise** :
   - Un libellé de bouton ne dépasse pas 2 à 4 mots (`+ Tâche`, `+ Nouveau client`, `Retour à l'accueil`).
   - Pas de phrases d'introduction creuses (*"Bienvenue dans votre espace tout-en-un pensé pour propulser votre productivité"* -> interdit).
   - Remplacer les sous-titres longs par une ligne fonctionnelle de 6 à 12 mots maximum si une explication est utile, sinon rien.

## 4. Cartes Galerie et couvertures

- **Cartes Galerie propres (`16:9`)** :
  - Utiliser `Aperçu de la carte -> Couverture` ou `Contenu de la page` avec des visuels homogènes **sans texte incrusté dans l'image** et **sans personnages stickman ou dessins enfantins**.
  - Fond uni très clair (`#F4F5F4`) bord à bord avec un pictogramme ou trait éditorial minimaliste centré, pour un rendu logiciel net.
  - **Zéro carte vide** dans une galerie livrée en démo.
- **Couverture de page d'accueil** :
  - Par défaut, **pas de grande bannière photo** sur le Cockpit si elle repousse les tâches en dessous du premier écran.
  - Si le projet demande une couverture identitaire, utiliser un visuel épuré compact ou réserver les couvertures aux fiches projets/portails.

## 5. Données de démonstration crédibles

- Un utilisateur qui ouvre le système pour la première fois doit voir immédiatement comment tout s'articule :
  - Remplir `3 à 5` lignes réalistes par base clé (jamais de noms clichés vides de sens ou génériques).
  - Renseigner des **dates proches de la période en cours** pour que les vues `Aujourd'hui`, `Calendrier` et `Planning Gantt` affichent du contenu réel dès le premier clic.
  - Prévoir une propriété `Démo` (case à cocher) ou un guide de nettoyage rapide pour vider les exemples en 10 secondes avant usage réel.
