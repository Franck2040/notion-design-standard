# Registre des décisions d'architecture : Notion Design Standard

## v1.0 à v1.7 (Capitalisation initiale)

- **Cockpit dense au premier écran** : suppression des grandes bannières et grilles de 6 liens décoratifs ; priorité aux tâches actives et à la capture rapide.
- **Source unique de vérité** : une donnée vit dans une seule base source, reliée par vues liées et relations.
- **Navigation propre sans flèche de renvoi** : suppression des mentions `@Page` dans le menu au profit de sous-pages directes ou de boutons `/button` configurés en `Aperçu centré` (`?pm=c`).
- **Limite native Calendrier Notion documentée** : orientation vers Notion Calendar pour toute grille horaire à 8 colonnes (heures + 7 jours), car la vue `Calendar` intégrée dans une page Notion ne gère ni axe horaire ni ligne temps réel.
- **Zéro scroll infini et zéro configuration acheteur** : séparation Actifs en haut / Terminés en bas, onglets multiples (`Liste`, `Par projet`, `Calendrier`, `Planning Gantt`), Galeries groupées verticalement (`GROUP BY` + `HIDE EMPTY`), et largeurs calibrées à `1440px`.
- **Protocole MCP puis Navigateur** : construction structurelle et données via API/MCP en premier, puis réglage des vues et `/button` dans `app.notion.com`, avec interdiction de réinjecter une balise `<database>` via `update_content` une fois les vues configurées.
- **Présentation et livraison commerciale** : captures HD natives pleine page après défilement complet, tutoriels situés (point de départ, zone, libellé exact, écran obtenu), et test complet de duplication sur compte gratuit vierge.

## v2.0 (Refonte complète en Skill Agent opérationnel)

- **Consolidation radicale** : passage de ~55 fichiers théoriques redondants à une structure Skill claire (`SKILL.md` + `AGENTS.md` + `rules/01` à `05` + `blueprints/` + `assets/` + `check_standard.py`).
- **But** : permettre à n'importe quelle IA de lire l'ensemble du standard rapidement sans saturer son contexte et d'appliquer immédiatement une organisation utile (sidebar structurée, zéro page inutile, noms simples), un design propre (icônes natives, zéro emoji, zéro tiret cadratin) et une vraie vérification bout en bout.
- **Audit automatisé élargi** : `scripts/check_standard.py` contrôle désormais non seulement l'intégrité du dépôt (liens, SVG, secrets, JSON), mais aussi l'absence stricte d'emojis et de tirets cadratins/demi-cadratins, et accepte `--check <fichier>` pour auditer n'importe quel livrable produit par une IA.
- **v2.1 (Auto-correction et adaptabilité)** : ajout de `rules/06-auto-correction-et-evolution.md` et assouplissement du Cockpit + Sidebar comme **recommandation argumentée par défaut** (avec alternatives 1 colonne minimaliste et Wiki), afin d'éviter le dogme rigide tout en garantissant l'auto-élagage avant livraison.
- **v2.2 (Design transversal Web, UI/UX, Visuels & Flyers)** : ajout de `rules/07-design-transversal-web-visuels-flyers.md` et intégration du lien compagnon `Franck2040/regles-creation-web`, plus explication explicite dans `SKILL.md` du « pourquoi » gestionnaire derrière chaque règle.
