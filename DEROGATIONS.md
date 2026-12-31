# Registre des dérogations

Règles : toute dérogation est écrite ici avant d'être appliquée (`.trivyignore`, `# nosemgrep: <règle>`,
`.gitleaksignore`). Durée maximale 90 jours, renouvelable après réexamen. Un secret réel ne se déroge jamais : on le révoque.

## Dérogations actives

| ID | Alerte | Outil | Justification | Mesure compensatoire | Responsable | Validé par | Échéance |
|---|---|---|---|---|---|---|---|
| (aucune) | | | | | | | |

## Dérogations levées

| ID | Alerte | Outil | Motif de la dérogation | Levée le | Action |
|---|---|---|---|---|---|
| D-001 | github-actions-mutable-action-tag (6 alertes) | Semgrep | Actions référencées par numéro de version | Mise à jour du pipeline | Actions épinglées par SHA de commit |
