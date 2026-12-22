# 04 : Protocole Notion (MCP + Navigateur), limites réelles et QA

Savoir dessiner un beau schéma ne suffit pas : Notion a des comportements techniques stricts qu'il faut maîtriser pour ne rien casser.

## 1. Ordre impératif de construction : MCP d'abord, Navigateur ensuite

| Phase | Canal à utiliser | Ce qu'il faut y faire | Règle critique |
| :--- | :--- | :--- | :--- |
| **Phase 1 : Structure & Données** | API / Connecteur MCP Notion | Créer pages, sous-pages, bases sources, propriétés, relations, rollups, formules, données de démo, et téléverser les images via `file-upload` | Ne pas tenter de régler les vues complexes ou les boutons `/button` par API si non supportés |
| **Phase 2 : Vues & Boutons** | Navigateur réel sur **`https://app.notion.com/p/<id>`** | Régler `Full width`, vues (`List`, `Gallery`, `Timeline`, `Calendar`), `GROUP BY`, `HIDE EMPTY`, masquer le titre des bases, ajuster `WIDTH` colonnes (`1440px`), créer et **cliquer** chaque bloc `/button` (`Aperçu centré`) | **INTERDICTION** de réinjecter ou éditer une balise `<database>` via `update_content` MCP une fois les vues réglées (Notion réinitialise la vue en Tableau par défaut et efface filtres/galerie) |
| **Phase 3 : Vérification visuelle** | Captures écran réelles | Ouvrir et inspecter **visuellement** les captures Haut, Milieu et Bas en Desktop (`1440x900`) et Mobile (`390x844`) | Ne jamais valider un écran sur un simple résumé texte ou appel API |

### Règles pratiques pour l'agent navigateur sur Notion

1. **Toujours ouvrir `https://app.notion.com/p/<page_id>`** (jamais `notion.so`, car la redirection entre domaines peut vider les fichiers prêts pour upload).
2. **Une action ciblée par étape** (clics et saisies natifs). **Interdit** d'injecter de gros scripts `eval` dans Notion (cause des timeouts OPFS React).
3. **Téléversement d'images** : privilégier l'upload via API MCP (`file-upload`) plutôt que l'explorateur de fichiers navigateur quand disponible.
4. **Après avoir testé un `/button`** : vérifier que la fiche créée apparaît dans la bonne base avec les bonnes propriétés initialisées, puis supprimer la fiche de test avant livraison.

## 2. Limites natives de Notion à ne jamais cacher ni promettre

| Ce que l'utilisateur demande souvent | Capacité réelle native de Notion | Réponse honnête et solution à appliquer |
| :--- | :--- | :--- |
| Planning horaire heure par heure avec ligne rouge temps réel (7 jours + colonne heures) | **Absent** de la vue `Calendar` intégrée dans une page Notion | Utiliser des propriétés Date + Heure dans la base `Tâches` et connecter **Notion Calendar** (`calendar.notion.so`, vue à 8 colonnes) |
| Bouton dans la page pour basculer tout le thème Clair/Sombre ou recolorer toutes les icônes | **Impossible** nativement par un `/button` Notion | Indiquer le raccourci natif Notion (`Ctrl + Maj + L` sur Windows / réglage Apparence) |
| Masquer les fiches des autres clients avec un simple filtre sur une base partagée | **Pas une sécurité réelle** : un invité peut remonter vers la source si elle est accessible | Créer une page autonome dédiée et isolée par client externe |
| Interface multilingue automatique | Les menus suivent les préférences de l'utilisateur, **pas** le contenu des blocs | Prévoir soit deux pages d'accueil liées aux mêmes bases, soit des libellés bilingues courts |
| Graphiques illimités sur compte gratuit | Notion limite certains usages Charts avancés selon le forfait | Tester le rendu sur **compte Notion gratuit vierge** avant d'annoncer la compatibilité gratuite |

## 3. Checklist QA obligatoire avant de dire « Terminé »

Ne jamais conclure `Terminé` sans avoir vérifié chaque ligne :

1. **Zéro erreur rédactionnelle** : `python scripts/check_standard.py` passe avec `0` erreur (0 emoji, 0 tiret cadratin, 0 secret).
2. **Test des boutons réels** : chaque `/button` (`+ Tâche`, `+ Projet`, navigation `Aperçu centré`, `Retour à l'accueil`) a été cliqué réellement, ouvre la bonne vue et crée dans la bonne base source (zéro doublon).
3. **Zéro troncature et zéro scroll parasite** : sur Desktop `1440x900` et Mobile `390x844`, aucun libellé de bouton n'est coupé (`+ PRO...`), aucune colonne ne déborde horizontalement, aucune carte de démo n'est cassée ou vide.
4. **Duplication sur compte vierge (si template partageable/vendable)** : dupliquer le lien dans un compte gratuit vierge distinct et vérifier que 100 % des relations, formules, vues et sous-pages fonctionnent après copie.

## 4. Format exact de livraison

Toujours rendre compte honnêtement en séparant :
- **`FAIT+PREUVE`** : éléments créés + IDs/URLs relus + captures inspectées.
- **`TESTÉ`** : gestes cliqués et résultat exact observé.
- **`NON TESTÉ`** : points restants (ex. forfait payant, mobile réel si testé uniquement en émulation).
- **`BLOQUÉ`** : impossibilité technique exacte et solution de contournement.
