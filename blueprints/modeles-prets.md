# Blueprints prêts à adapter : 3 architectures Notion complètes

Utiliser ces gabarits comme point de départ exact. Adapter les noms aux besoins du client en conservant **la logique Source Unique, la Sidebar gauche, les vrais `/button`, et le zéro scroll infini**.

---

## Blueprint A : Studio / Freelance (Gestion clients, projets, factures et portails)

### 1. Bases sources (rangées dans `Archives & Sources` en bas du Cockpit)
| Base maître | Propriétés essentielles | Relations |
| :--- | :--- | :--- |
| `Clients` | Nom, Statut (`Prospect`, `Actif`, `Terminé`), Contact, Email, Lien portail, Démo | `-> Projets`, `-> Factures` |
| `Projets` | Titre, Client, Statut (`Cadrage`, `En cours`, `Validation`, `Livré`), Dates (Début/Fin), Tours révision max, Lien livrable | `-> Client`, `-> Tâches`, `-> Révisions` |
| `Tâches` | Nom, Statut (`À faire`, `En cours`, `En attente`, `Terminée`), Priorité, Date (avec heure), Projet | `-> Projet` |
| `Révisions` | Titre, Tour (`V1`, `V2`, `Final`), Statut (`À revoir`, `Validé`), Note client, Date | `-> Projet` |
| `Factures` | N° pièce, Client, Type (`Devis`, `Facture`), Montant HT, Statut (`Brouillon`, `Envoyé`, `Payé`, `En retard`), Échéance | `-> Client`, `-> Projet` |
| `Ressources` | Titre, Catégorie (`Script`, `Email`, `Checklist`, `Modèle`), Contenu | (aucune ou `-> Projet`) |

### 2. Disposition du Cockpit (`Full width`, 2 colonnes)
- **Colonne gauche : Sidebar (~23 %)**
  1. En-tête court (`home` + Nom du studio)
  2. `ACTIONS RAPIDES` : `/button` `+ Tâche`, `/button` `+ Projet`, `/button` `+ Client`, `/button` `+ Facture` (tous ouvrant la fiche créée en `Aperçu centré`)
  3. `SECTIONS` : `/button` `Tâches`, `/button` `Projets`, `/button` `Clients`, `/button` `Finances`, `/button` `Ressources`, `/button` `Portails Clients` (configurés en `Ouvrir une page -> Aperçu centré` `?pm=c`)
  4. `AIDE` : toggle court `Démarrer en 5 minutes`
- **Colonne droite : Zone principale (~77 %)**
  1. `Tâches prioritaires` (vues liées : `[Aujourd'hui]` `[Cette semaine]` `[Par projet]` `[Terminées]`, `LOAD LIMIT = 8`)
  2. `Projets actifs` (vues liées : `[Galerie actifs]` `[Planning Gantt]` `[Calendrier]` `[Livrés]`)
  3. `À encaisser et relances` (vue compacte filtrée `Statut != Payé` pour voir tout retard immédiatement)

### 3. Sous-pages (100 % pleine largeur, sans sidebar)
- Ligne 1 : 2 colonnes (`Retour à l'accueil` à gauche + `+ Nouveau [objet]` à droite).
- Ligne 2 : base dédiée avec onglets complets, séparation `Actifs` en haut et `Terminés` en bas, largeurs calibrées pour `1440px`.
- `Portails Clients` : contient uniquement des **pages autonomes** copiables par client (brief, étapes, livrables du client uniquement, aucune donnée financière interne).

---

## Blueprint B : Organisation Personnelle (Travail, Études, Projets et Quotidien sans surcharge)

Conçu pour un utilisateur très chargé qui gère plusieurs domaines de vie sans vouloir 15 sous-menus vides.

### 1. Bases sources (uniques)
| Base maître | Propriétés essentielles |
| :--- | :--- |
| `Tâches` | Nom, Domaine (`Travail`, `Études`, `Perso`, `Admin`), Statut (`À faire`, `En cours`, `En attente`, `Terminée`), Date & heure, Priorité, Projet |
| `Projets` | Nom, Domaine, Statut (`Actif`, `En pause`, `Terminé`), Échéance, Progression (rollup sur tâches) |
| `Notes & Idées` | Titre, Type (`Idée`, `Cours`, `Réflexion`, `Référence`), Domaine, Projet, Date création, À traiter (checkbox), Source URL |
| `Échéances & Candidatures` | Nom, Catégorie, Statut, Date action, Date relance, Lien (optionnel selon besoin réel) |

### 2. Disposition du Cockpit (`Full width`, 2 colonnes)
- **Colonne gauche : Sidebar (~22 %)**
  1. `ACTIONS RAPIDES` : `/button` `+ Tâche`, `/button` `+ Note rapide` (sans champ obligatoire à la capture), `/button` `+ Projet`
  2. `SECTIONS` : boutons `Aperçu centré` vers `Tâches`, `Projets`, `Notes`, `Calendrier` (et `Candidatures` uniquement si actif)
  3. Lien direct vers `Notion Calendar` (`calendar.notion.so`) pour l'affichage horaire 8 colonnes (heures + 7 jours)
- **Colonne droite : Zone principale (~78 %)**
  1. `Inbox à trier` (Notes avec `À traiter = true`, tri plus récent en haut, `LOAD LIMIT = 5`)
  2. `Tâches du jour` (`[Aujourd'hui]` `[Cette semaine]` `[En attente]` `[Par domaine]` `[Terminées]`)
  3. `Projets en cours` (`[Actifs en galerie]` `[Planning Gantt]` `[Terminés]`)

---

## Blueprint C : Base Connaissances / Wiki d'Équipe sans doublon

### 1. Structure minimale (2 bases suffisent)
| Base | Propriétés | Rôle |
| :--- | :--- | :--- |
| `Documents & Guides` | Titre, Pôle (`Technique`, `Design`, `Admin`, `Procédure`), Statut (`Brouillon`, `À relire`, `Validé`, `Obsolète`), Mainteneur, Date mise à jour, Source externe | Remplace 40 pages libres impossibles à retrouver |
| `Actions & Demandes` | Titre, Document lié, Responsable, Statut, Échéance | Relie les mises à jour documentaires aux vraies tâches |

### 2. Règles anti-chaos
- Jamais de notes importantes isolées hors de la base `Documents & Guides`.
- Toute fiche archivée garde son lien source et son statut `Obsolète` au lieu d'être détruite sans trace.
- L'accueil affiche uniquement `À relire / À mettre à jour` en haut et `Guides validés par pôle` (Galerie groupée verticalement avec `HIDE EMPTY`) juste en dessous.
