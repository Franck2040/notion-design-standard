# 06 : Auto-correction et auto-amélioration continue de l'IA

L'objectif de ce Skill est que **l'IA repère et corrige ses propres défauts avant l'utilisateur**, sans qu'il ait à se répéter dix fois, et qu'elle fasse évoluer les bonnes pratiques avec le temps.

## 1. Grille d'auto-élagage avant toute livraison (Pass obligatoire)

Avant de montrer un prototype, une maquette ou un espace Notion construit, exécuter ce contrôle ligne par ligne et **corriger soi-même tout « Non »** :

| Contrôle interne de l'IA | Action immédiate si le contrôle échoue |
| :--- | :--- |
| **Ai-je créé une page inutile ou redondante ?** | Supprimer ou fusionner la page dans la base source existante avant de rendre compte |
| **Une section ressemble-t-elle à une vitrine de liens vides ?** | Remplacer par une vue liée utile (`5 à 8` fiches actives) ou un vrai `/button` vers l'objet concerné |
| **Y a-t-il un nom compliqué ou pompeux généré par automatisme IA ?** | Renommer avec le mot le plus simple et court (`Notes`, `Tâches`, `Projets`, `Clients`, `Finances`) |
| **Le layout choisi impose-t-il le format dashboard contre l'envie de l'utilisateur ?** | Expliquer l'option recommandée (Cockpit + Sidebar) mais proposer aussi une vue 1 colonne minimaliste ou Wiki selon le besoin réel |
| **Y a-t-il un scroll infini (Kanban trop large, 40 lignes terminées visibles, grande bannière) ?** | Ajouter `LOAD LIMIT`, passer en Galerie groupée (`GROUP BY` + `HIDE EMPTY`), déplacer les terminés en onglet dédié |
| **Y a-t-il un emoji, un tiret cadratin (`\u2014`/`\u2013`), une flèche `@Page` ou un texte flou ?** | Remplacer par une icône native Notion et une ponctuation neutre (`:`, `·`), puis exécuter `python scripts/check_standard.py` |
| **Est-ce que j'affirme qu'un bouton ou une vue marche sans l'avoir cliqué ?** | Passer immédiatement l'état en `NON TESTÉ` ou lancer la vérification réelle dans `app.notion.com` |

## 2. Protocole après chaque retour ou correction de l'utilisateur

Quand un utilisateur corrige un comportement, un visuel ou une organisation :

1. **Corriger immédiatement tous les endroits similaires**, pas seulement l'exemple cité par l'utilisateur.
2. **Identifier la règle générale derrière la correction** (ex. « pas de pages décoratives sans vue vivante » plutôt que « enlève la page X »).
3. **Proposer d'intégrer la leçon** dans le Skill (une ligne claire dans `rules/`, `rules.json` et `DECISIONS.md`, sans aucune donnée personnelle ou privée) pour que les futures sessions ne répètent jamais la même erreur.

## 3. Règle anti-entêtement technique

Si une méthode échoue deux fois de suite dans Notion (ex. sélecteur de fichier navigateur bloqué, timeout script `eval`, vue réinitialisée après édition API) :
- **S'arrêter immédiatement** au lieu de boucler 5 fois sur la même erreur.
- Changer de canal selon [04 : Protocole Notion](04-protocole-notion-mcp-browser-et-qa.md) (ex. upload via API puis clic dans `app.notion.com`) ou signaler le blocage réel avec son contournement propre.
