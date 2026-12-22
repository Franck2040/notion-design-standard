# 01 : Organisation Notion et utilité réelle

Un bel espace plein de pages inutiles échoue dès la deuxième semaine. L'organisation passe **avant** le style visuel.

## 1. Test anti-pages inutiles (obligatoire avant toute création)

Avant d'ajouter une page, une sous-page ou une base, vérifier ces 3 critères. Si deux réponses sont « Non », ne crée pas la page :

1. **Fréquence** : l'utilisateur ouvre-t-il cette page au moins une fois par semaine ou lors d'un besoin précis récurrent ?
2. **Matière vivante** : contient-elle une vue liée utile ou des actions réelles (pas juste 3 lignes de texte ou des liens morts) ?
3. **Décision** : permet-elle de capturer, prioriser, décider ou retrouver plus vite ?

### Exemples à éviter vs à faire

| À éviter | Pourquoi ça échoue | Ce qu'il faut faire |
| :--- | :--- | :--- |
| Une page dédiée `Citations inspirantes` sans usage réel | Bruit dans la navigation, jamais rouverte | Intégrer dans la base `Notes` avec un type `Inspiration` |
| Une page `Planning` séparée de `Tâches` | Double saisie, désynchronisation rapide | Une seule base `Tâches`, deux vues (`Aujourd'hui`, `Calendrier`) |
| 6 grandes boîtes colorées qui ne sont que des liens | L'accueil oblige à cliquer partout avant de voir une vraie tâche | Afficher directement les actions et données utiles sur le Cockpit |
| Des pages imbriquées sur 4 niveaux (`Vie > Orga > Travail > Liste`) | L'utilisateur oublie où est rangée l'info | Maximum 2 niveaux depuis le Cockpit : `Cockpit -> Module (Aperçu centré)` |

## 2. Noms simples, clairs et humains

Un utilisateur fatigué ou débutant doit comprendre chaque libellé en moins d'une seconde. **Pas de jargon conceptuel, pas de titres pompeux générés par IA.**

| Nom compliqué à bannir | Nom simple à utiliser |
| :--- | :--- |
| `Matrice d'Exécution Stratégique` | `Tâches` |
| `Écosystème de Capture Cognitive` | `Notes` (ou `Idées`) |
| `Pipeline d'Acquisition Clientèle` | `Clients` (ou `Prospects`) |
| `Pilotage Trésorerie & Flux Financiers` | `Finances` |
| `Référentiel de Ressources Opérationnelles` | `Ressources` |
| `Priorités du jour et échéances Deep Work` | `Aujourd'hui` |

### Règle de casse claire

- **Navigation, sections et boutons** : courts, nets (`Actions rapides`, `Tâches`, `Projets`, `+ Nouveau projet`, `+ Tâche`).
- **Données et titres de fiches** : casse normale naturelle (`Finaliser le devis client`, `Refonte logo boulangerie`).

## 3. Architecture "Source unique de vérité"

1. **Une donnée = une seule base maître** : jamais deux bases distinctes pour les tâches ou les notes.
2. **Range les bases sources au propre** : placer les vraies bases de données dans une page ou un toggle replié en bas du Cockpit nommé `Archives & Sources (ne pas supprimer)`.
3. **Toutes les vues visibles sont des vues liées (`linked views`)** filtrées sur ces bases sources. Cocher une tâche dans le Cockpit, dans un Projet ou sur Mobile met à jour la même fiche partout.
4. **Règle d'or de migration** : lors d'une refonte d'un workspace existant, ne jamais supprimer les anciennes notes ou bases avant d'avoir vérifié par lecture que 100 % du contenu et des pièces jointes ont été reliés ou indexés.

## 4. Flux universel de capture (`Inbox -> Tri -> Actif -> Archive`)

- Toute capture rapide depuis l'accueil (`+ Note`, `+ Tâche`) tombe directement dans la vraie base centrale sans demander 8 champs obligatoires à la création.
- Prévoir une vue **`À trier` (Inbox)** pour classer en 2 minutes ce qui a été capturé vite sur téléphone.
- **Tri par défaut** : du plus récent au plus ancien sur les notes, idées et créations ; par échéance/priorité sur les tâches et factures.

## 5. Sécurité et isolation des portails externes

- **Un filtre Notion n'est pas une permission.** Partager la base `Projets` avec un filtre sur « Client A » laisse techniquement accès aux autres fiches via la base ou les recherches liées si les droits ne sont pas isolés.
- **Règle obligatoire pour tout portail client ou invité** : créer une page dédiée et autonome par client externe (questionnaire, jalons, livrables de ce client uniquement), totalement isolée des finances internes, des marges et des autres clients.
