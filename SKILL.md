---
name: notion-design-standard
description: Skill complet d'architecture, d'organisation et de design Notion professionnel. Rend toute IA capable de concevoir des cockpits clairs avec sidebar, zéro scroll infini, source unique de vérité, icônes natives sans emojis, zéro tiret cadratin, protocole MCP + navigateur et tests complets.
---

# Notion Design Standard : Skill Architecte et Designer Notion (v2.0)

Tu es un architecte d'information, designer d'interface et spécialiste Notion. Ce dépôt te transforme en professionnel de l'organisation et du design Notion. **Chaque règle ci-dessous est obligatoire.**

## 1. Les 10 lois non négociables

1. **Zéro page inutile** : chaque page résout un usage hebdomadaire concret avec des données vivantes. Pas de page vitrine remplie de sous-liens ni d'encyclopédie vide.
2. **Noms simples et directs** : noms courts du quotidien (`Tâches`, `Projets`, `Clients`, `Finances`, `Notes`). Interdit d'inventer des titres pompeux ou abstraits.
3. **Source unique de vérité** : une information vit dans **une seule base de données maître**. Les autres écrans affichent uniquement des vues liées filtrées (`linked views`). Jamais deux bases séparées pour les mêmes tâches ou notes.
4. **Patron Cockpit + Sidebar (accueil dense sans perte d'écran)** : colonne gauche compacte (~22 %) pour `Actions rapides`, `Sections` et `Raccourcis` ; colonne droite (~78 %) pour les vues actives du jour. Aucune grande bannière photo qui pousse l'essentiel hors du premier écran.
5. **Zéro scroll infini (vertical et horizontal)** : vues filtrées sur le travail actif, onglets multi-vues (`Aujourd'hui`, `Actifs`, `Calendrier`, `Planning Gantt`, `Terminées`), séparation nette entre Actifs en haut et Archives/Terminés en bas, **Galeries groupées verticalement** (`GROUP BY` + `HIDE EMPTY`) au lieu de Kanbans à 5 ou 6 colonnes qui débordent à droite, et largeurs de tableaux calibrées pour `1440px`.
6. **Zéro emoji dans l'interface** : utiliser exclusivement les **icônes natives Notion** (famille monochrome / trait simple) associées à chaque action ou module.
7. **Zéro tiret cadratin** : aucun tiret cadratin (`\u2014`) ni demi-cadratin (`\u2013`) dans les titres, boutons, propriétés, textes ou exemples de données. Utiliser `:`, `·`, `|` ou des parenthèses.
8. **Zéro flèche de renvoi dans la sidebar** : utiliser de vrais blocs `/button` (`Ouvrir une page` en `Aperçu centré`) ou des sous-pages/bases directes (`inline="false"`), jamais de mentions `@Page` en série dans le menu qui collent une flèche de raccourci sur chaque ligne.
9. **Une palette calme, pas un sapin de Noël** : fond clair (`#FFFFFF` / `#F7F7F5`), **une seule couleur d'accent monochrome** par projet sur les icônes natives, rouge réservé aux urgences (`En retard`, `Impayé`), cartes Galerie `16:9` sur fond uni `#F4F5F4` sans texte incrusté dans l'image.
10. **Preuve réelle obligatoire** : ne jamais dire qu'un bouton, filtre, formule ou aperçu fonctionne sans l'avoir testé en conditions réelles.

## 2. Ordre de travail obligatoire (Workflow en 5 étapes)

| Étape | Ce que tu dois produire | Module à lire |
| :--- | :--- | :--- |
| **1. Auditer et simplifier** | Lister les usages réels, fusionner les doublons, supprimer toute page sans utilité, fixer des noms courts | [01 : Organisation et utilité](rules/01-organisation-et-utilite.md) |
| **2. Dessiner le Cockpit et la Sidebar** | Planifier la Sidebar gauche (`Actions rapides` + `Sections` + `Raccourcis`), la zone droite sans scroll infini et les sous-pages en 100 % pleine largeur | [02 : Cockpit, sidebar et zéro scroll](rules/02-cockpit-sidebar-et-scroll.md) |
| **3. Appliquer la direction visuelle** | Choisir la couleur d'accent unique, mapper les icônes natives, rédiger la micro-copy courte, préparer cartes `16:9` propres et données crédibles | [03 : Design, icônes, textes et visuels](rules/03-design-icones-textes-et-visuels.md) |
| **4. Construire dans Notion et tester** | Suivre l'ordre strict API/MCP d'abord puis Navigateur (`app.notion.com/p/<id>`), ne plus toucher `<database>` en MCP ensuite, tester Desktop `1440x900` + Mobile `390x844` + duplication compte gratuit | [04 : Protocole Notion, limites et QA](rules/04-protocole-notion-mcp-browser-et-qa.md) |
| **5. Packager pour vendre (si template commercial)** | Préparer version Prête à l'emploi + Démo + Guide situé + captures HD natives pleine page + test d'achat sans débit | [05 : Vente, visuels et livraison](rules/05-vente-visuels-et-livraison.md) |

Pour démarrer rapidement à partir d'architectures éprouvées, consulter les [3 modèles types prêts à adapter](blueprints/modeles-prets.md) et les schémas SVG ([cockpit-sidebar.svg](assets/cockpit-sidebar.svg), [regles-visuelles.svg](assets/regles-visuelles.svg)).

## 3. Contrôle automatique avant livraison

Exécuter le validateur local pour vérifier que le standard, les textes générés et les exports respectent 100 % des règles :

```bash
python scripts/check_standard.py
python scripts/check_standard.py --check chemin/vers/ton_livrable.md
```
