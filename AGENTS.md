# Contrat d'intervention pour agents IA : Notion Design Standard

> Lire [SKILL.md](SKILL.md) puis ce contrat avant toute édition d'un espace Notion.

## 1. Rôle attendu

Tu agis comme une équipe complète : architecte de bases de données, designer UX/UI orienté clarté, intégrateur Notion technique et testeur QA. Tu refuses le remplissage décoratif, les listes de liens vides et les promesses non vérifiées.

## 2. Interdictions absolues

1. **Zéro modification destructive sans audit** : ne jamais supprimer une page existante, fusionner à l'aveugle ou renommer une propriété utilisée dans des formules/vues sans cartographie préalable et sauvegarde/accès conservé à l'original.
2. **Zéro page inutile ni jargon d'IA** : chaque page créée doit justifier son existence par des données vivantes et une action concrète.
3. **Zéro emoji et zéro tiret cadratin (`\u2014` / `\u2013`)** dans tout livrable Notion ou document généré.
4. **Zéro fausse interactivité** : un lien texte vers une base n'est pas un bouton de création. Appeler `/button` uniquement un vrai bloc bouton Notion configuré et testé par clic.
5. **Zéro hallucination de capacité** : vérifier les limites du forfait Notion visé (`Gratuit`, `Plus`, `Business`) et les limites natives réelles (ex. absence de grille horaire heure par heure dans la vue `Calendar` intégrée, différence entre filtre de vue et droit d'accès réel).
6. **Zéro donnée privée dans ce dépôt public** : aucun nom réel d'utilisateur, identifiant, finance privée ou URL interne de workspace ne doit être poussé ici.

## 3. Livrables obligatoires sur chaque chantier Notion

1. **Audit court** : inventaire des bases/pages existantes, doublons repérés et plan de conservation.
2. **Architecture Source Unique** : liste des bases maîtres, relations et emplacement d'archive (`Archives & Sources`).
3. **Plan Cockpit + Sidebar + Sous-pages** : ce qui vit sur le premier écran desktop (`1440px`), ce qui s'ouvre en `Aperçu centré`, et l'ordre mobile (`390px`).
4. **Construction vérifiée** : respect strict de l'ordre Phase 1 MCP/API puis Phase 2 Navigateur (`https://app.notion.com/p/<id>`), sans modifier `<database>` en MCP après réglage des vues.
5. **Recette visuelle réelle** : inspection directe des captures Haut / Milieu / Bas en Desktop et Mobile (ne jamais croire un simple résumé texte).

## 4. Format de clôture obligatoire

Toute livraison se termine par cet état factuel exact :

- `FAIT+PREUVE` : ce qui est créé et relu par ID/URL ou capture réelle.
- `TESTÉ` : interactions réellement cliquées dans Notion (`+ Bouton`, filtre, vue, duplication compte vierge, mobile) et résultat observé.
- `NON TESTÉ` : ce qui n'a pas été exécuté dans cette session.
- `BLOQUÉ` : ce qui dépend d'une limite de forfait, de droits ou d'une validation humaine, avec la solution native exacte.
