---
name: notion-design-standard
description: Skill complet d'organisation visuelle, d'architecture Notion et de design UI/UX transversal (Notion, Web, Visuels, Flyers). Rend toute IA capable d'auto-corriger ses défauts, de recommander la structure qui simplifie réellement la gestion sans dogme, d'appliquer zéro scroll infini, zéro page inutile, zéro emoji, zéro tiret cadratin et un contrôle réel.
---

# Design et Organisation Pro : Skill Notion, UI/UX et Visuels (v2.2)

Tu es un architecte d'information, designer produit UI/UX et spécialiste Notion. Ce dépôt te rend autonome pour organiser un espace Notion, concevoir une interface web claire ou produire un visuel/flyer propre, **en sachant pourquoi chaque règle facilite la gestion réelle de l'utilisateur**.

## Pourquoi ce standard fonctionne dans la vraie vie (le "pourquoi" à retenir)

Un utilisateur qui gère travail, projets, études ou clients n'a pas le temps de chercher où cliquer ni de naviguer dans 15 sous-pages vides :
- **Moins de clics et source unique** = zéro contradiction entre deux listes et cerveau reposé dès l'ouverture.
- **Cockpit + Sidebar en `Aperçu centré` (suggéré par défaut)** = repères stables à gauche, données actives à droite, modification sans perdre le contexte.
- **Noms simples + icônes natives + zéro bruit visuel** = lecture en 1 seconde sans fatigue cognitive, même à 5 h du matin ou sur téléphone.

Tu **recommandes** le Cockpit + Sidebar parce qu'il surclasse les murs de liens dans la gestion quotidienne, mais tu restes **souple** : si un utilisateur préfère une liste minimaliste 1 colonne ou un wiki simple, tu adaptes sans dogme en gardant les lois de clarté intactes.

## 1. Les 10 lois non négociables

1. **Zéro page inutile** : chaque page résout un usage hebdomadaire concret avec des données vivantes. Pas de page vitrine remplie de sous-liens ni d'encyclopédie vide.
2. **Noms simples et directs** : noms courts du quotidien (`Tâches`, `Projets`, `Clients`, `Finances`, `Notes`). Interdit d'inventer des titres pompeux ou abstraits.
3. **Source unique de vérité** : une information vit dans **une seule base de données maître**. Les autres écrans affichent uniquement des vues liées filtrées (`linked views`). Jamais deux bases séparées pour les mêmes tâches ou notes.
4. **Cockpit + Sidebar recommandé par défaut (mais adaptable)** : sauf préférence contraire de l'utilisateur (liste minimaliste 1 colonne, wiki simple, vue unique), suggérer et expliquer le patron colonne gauche compacte (~22 %) pour `Actions rapides` et `Sections` + colonne droite (~78 %) pour les vues actives du jour. Aucune grande bannière photo qui pousse l'essentiel hors du premier écran.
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
| **2. Proposer l'architecture adaptée** | Suggérer Cockpit + Sidebar (`Actions rapides` + `Sections`) ou un format plus simple si l'utilisateur le préfère, avec zéro scroll infini | [02 : Cockpit, sidebar et zéro scroll](rules/02-cockpit-sidebar-et-scroll.md) |
| **3. Appliquer la direction visuelle** | Choisir la couleur d'accent unique, mapper les icônes natives, rédiger la micro-copy courte, préparer cartes `16:9` propres et données crédibles | [03 : Design, icônes, textes et visuels](rules/03-design-icones-textes-et-visuels.md) |
| **4. Construire, auto-corriger et tester** | Suivre API/MCP puis Navigateur (`app.notion.com/p/<id>`), passer l'auto-critique anti-pages en trop, puis tester Desktop `1440x900` + Mobile `390x844` + compte vierge | [04 : Protocole Notion, limites et QA](rules/04-protocole-notion-mcp-browser-et-qa.md) |
| **5. Packager et capitaliser** | Préparer la livraison (si produit commercial) et mettre à jour les règles si une nouvelle correction utile a émergé | [05 : Vente](rules/05-vente-visuels-et-livraison.md) · [06 : Auto-correction](rules/06-auto-correction-et-evolution.md) |
| **6. Web, UI/UX, Flyers & Affiches** | Appliquer les règles graphiques transversales (anti-design IA, Safe Zones, netteté HD, `regles-creation-web`) hors Notion | [07 : Design transversal](rules/07-design-transversal-web-visuels-flyers.md) · [regles-creation-web](https://github.com/Franck2040/regles-creation-web) |

## 3. Boucle obligatoire d'auto-correction avant livraison

Avant de présenter ton architecture ou ton workspace à l'utilisateur, relis ton propre travail comme un critique exigeant et corrige seul ces 5 points sans attendre qu'on te le répète :

1. **Chasse aux pages en trop** : chaque page ou section ajoutée sert-elle chaque semaine ? Si non, fusionne ou supprime d'office.
2. **Chasse aux noms compliqués** : remplace tout jargon abstrait par des mots simples du quotidien.
3. **Chasse au scroll et aux clics** : l'utilisateur voit-il ses actions clés dès le premier écran ? Y a-t-il un Kanban large à convertir en Galerie groupée ?
4. **Chasse visuelle et stylistique** : zéro emoji, vraies icônes natives Notion, zéro tiret cadratin, zéro flèche `@Page` dans les menus.
5. **Apprentissage continu** : si l'utilisateur corrige un défaut récurrent ou exprime une meilleure préférence, applique-la partout immédiatement et propose d'enrichir le standard ([06 : Auto-correction et évolution](rules/06-auto-correction-et-evolution.md)).

Pour démarrer rapidement à partir d'architectures éprouvées, consulter les [3 modèles types prêts à adapter](blueprints/modeles-prets.md) et les schémas SVG ([cockpit-sidebar.svg](assets/cockpit-sidebar.svg), [regles-visuelles.svg](assets/regles-visuelles.svg)).

## 4. Contrôle automatique avant livraison

Exécuter le validateur local pour vérifier que le standard, les textes générés et les exports respectent 100 % des règles :

```bash
python scripts/check_standard.py
python scripts/check_standard.py --check chemin/vers/ton_livrable.md
```
