# Rapport d'audit de sécurité

## 1. Contexte et périmètre
Audit white box d'une application Django de démonstration avant mise en production.
Aucun serveur de production utilisé : analyses sur des runners GitHub éphémères.

## 2. Démarche
Cartographie (entrées : `/`, `/search/` ; données : SQLite) puis analyses automatiques et revue manuelle.

## 3. Pipeline
| Contrôle | Outil | Blocage |
|---|---|---|
| Secrets et historique Git | Gitleaks 8.30.1 | tout secret |
| Code (multi-langage) | Semgrep 1.189.0 | sévérité ERROR |
| Dépendances et configuration | Trivy 0.69.3 | HIGH, CRITICAL |

## 4. Failles trouvées et corrections
| Faille | Fichier | Sévérité | Détectée par | Correction | Statut |
|---|---|---|---|---|---|
| (à remplir avec les résultats réels) | | | | | |

## 5. Dérogations
Voir DEROGATIONS.md.

## 6. Preuves
Captures : PR bloquée, PR verte, règle de protection de branche, artefacts.

## 7. Limites et suites
Pas de test dynamique (DAST) ; épingler les actions et images par SHA / digest ; ajouter Dependabot.
