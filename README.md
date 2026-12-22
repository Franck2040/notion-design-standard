# Notion Design Standard : Skill Organisation, UI/UX et Design Visuel (v2.2)

> Référentiel et **Agent Skill** complet pour rendre toute IA professionnelle en **organisation visuelle Notion**, **design UI/UX**, **pages web**, **carrousels et flyers**, sans pages inutiles, sans jargon, sans emojis et sans scroll infini.

Ce dépôt explique **pourquoi** une organisation claire (comme un Cockpit avec Sidebar compacte) facilite concrètement la gestion quotidienne, **comment** l'IA doit s'auto-corriger avant de livrer, et renvoie vers **[Franck2040/regles-creation-web](https://github.com/Franck2040/regles-creation-web)** pour la méthode complète de création web.

## Utiliser ce dépôt comme Skill avec une IA

### Option 1 : Installation directe en Skill (Antigravity / Claude Code / Codex / Cursor)

Cloner ou copier ce dossier dans votre répertoire de skills (`skills/notion-design-standard/`). L'IA détecte automatiquement [SKILL.md](SKILL.md) grâce à son en-tête standard et applique les règles dès qu'une demande touche à Notion.

### Option 2 : Amorce prête à coller dans n'importe quelle IA (ChatGPT, Claude Web, Gemini)

Fournir l'URL de ce dépôt et coller cette consigne :

```text
Lis SKILL.md et AGENTS.md dans Franck2040/notion-design-standard, puis applique rules/01 à rules/07, blueprints/modeles-prets.md et (si Web/UI/Visuel) https://github.com/Franck2040/regles-creation-web.
Suggère l'organisation la plus adaptée pour faciliter la gestion réelle (par défaut Cockpit avec sidebar compacte et Actions rapides, ou format plus simple si préférable), sans page inutile, noms simples, source unique, zéro scroll infini, zéro emoji, zéro tiret cadratin, pas de style IA générique (zéro pastille point + texte), auto-correction avant de livrer et contrôle réel.
```

## Contenu du dépôt (lecture rapide et progressive)

| Fichier | Rôle exact |
| :--- | :--- |
| [SKILL.md](SKILL.md) | Point d'entrée Skill : les 10 lois non négociables et le workflow complet en 5 étapes |
| [AGENTS.md](AGENTS.md) | Contrat strict d'exécution, interdictions et format de clôture vérifiable (`FAIT+PREUVE`, `TESTÉ`, `NON TESTÉ`, `BLOQUÉ`) |
| [rules/01-organisation-et-utilite.md](rules/01-organisation-et-utilite.md) | Organisation pro : test anti-pages inutiles, nommage simple, source unique de vérité, Inbox et sécurité des portails |
| [rules/02-cockpit-sidebar-et-scroll.md](rules/02-cockpit-sidebar-et-scroll.md) | Patron Cockpit + Sidebar (`Actions rapides`, `Sections`, `Aperçu centré`), zéro scroll infini, sous-pages 100 % largeur et ordre mobile |
| [rules/03-design-icones-textes-et-visuels.md](rules/03-design-icones-textes-et-visuels.md) | Esthétique SaaS calme : palette, table des icônes natives, zéro emoji, zéro tiret cadratin, micro-copy courte, cartes Galerie `16:9` |
| [rules/04-protocole-notion-mcp-browser-et-qa.md](rules/04-protocole-notion-mcp-browser-et-qa.md) | Exécution technique : ordre API/MCP puis Navigateur (`app.notion.com`), pièges destructifs, limites natives et recette QA |
| [rules/05-vente-visuels-et-livraison.md](rules/05-vente-visuels-et-livraison.md) | Commercialisation : captures HD pleine page, tutoriels situés, contrôle netteté et test d'achat sans débit |
| [rules/06-auto-correction-et-evolution.md](rules/06-auto-correction-et-evolution.md) | Auto-élagage avant livraison, protocole d'amélioration continue après correction utilisateur et règle anti-entêtement |
| [rules/07-design-transversal-web-visuels-flyers.md](rules/07-design-transversal-web-visuels-flyers.md) | Design transversal (Web, UI/UX, Flyers, Affiches, Bannières, Canva, Safe Zones) + référence `regles-creation-web` |
| [blueprints/modeles-prets.md](blueprints/modeles-prets.md) | 3 plans de montage concrets prêts à adapter (Studio Freelance, Organisation Personnelle, Base Connaissances) |
| [rules/rules.json](rules/rules.json) | Registre structuré des règles (`RGL-001` à `RGL-015`) |
| [scripts/check_standard.py](scripts/check_standard.py) | Script d'audit automatique (liens, SVG, secrets, zéro emoji, zéro tiret cadratin) |

## Schémas visuels rapides

- Architecture Cockpit + Sidebar : [assets/cockpit-sidebar.svg](assets/cockpit-sidebar.svg)
- Règles visuelles et erreurs à éviter : [assets/regles-visuelles.svg](assets/regles-visuelles.svg)

## Contrôle automatique local

```bash
python scripts/check_standard.py
```

Pour auditer un document ou un export Markdown généré avant livraison :

```bash
python scripts/check_standard.py --check mon-livrable.md
```

## Confidentialité

Ce dépôt est **public et 100 % générique**. Il ne contient aucune donnée personnelle, aucun identifiant privé, aucune finance réelle et aucun contenu de workspace privé.
