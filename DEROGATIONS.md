# Registre des dérogations

Règles : toute dérogation est écrite ici avant d'être appliquée (`.trivyignore`, `# nosemgrep: <règle>`,
`.gitleaksignore`). Durée maximale 90 jours, renouvelable après réexamen. Un secret réel ne se déroge jamais : on le révoque.

## Dérogations actives

| ID | Alerte | Outil | Justification | Mesure compensatoire | Responsable | Validé par | Échéance |
|---|---|---|---|---|---|---|---|
| D-002 | express-check-csurf-middleware-usage (node-app/server.js, ligne 3) | Semgrep | Règle générique sur Express (sévérité INFO, impact HIGH). L'application n'a ni session ni cookie et n'expose que des routes GET : une attaque CSRF suppose des actions authentifiées par cookie | Toute route POST, PUT ou DELETE, ou toute session, doit s'accompagner d'une protection CSRF avant fusion. La dérogation est liée à la ligne 3 : si le code bouge, l'alerte revient | Équipe de développement | En attente de validation | 31/03/2027 |

## Dérogations levées

| ID | Alerte | Outil | Motif de la dérogation | Levée le | Action |
|---|---|---|---|---|---|
| D-001 | github-actions-mutable-action-tag (6 alertes) | Semgrep | Actions référencées par numéro de version | Mise à jour du pipeline | Actions épinglées par SHA de commit |
