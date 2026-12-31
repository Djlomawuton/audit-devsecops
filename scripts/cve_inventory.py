#!/usr/bin/env python3
"""Inventaire des CVE a partir d'un rapport Trivy (JSON).
Ajoute un responsable et une echeance selon la severite.
Usage : python scripts/cve_inventory.py trivy-report.json AAAA-MM-JJ "Responsable" > inventaire.csv"""
import csv
import json
import sys
from datetime import date, timedelta

DELAI_JOURS = {"CRITICAL": 2, "HIGH": 7, "MEDIUM": 30, "LOW": 90, "UNKNOWN": 90}
ORDRE = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3, "UNKNOWN": 4}


def main(path, detection, responsable):
    d0 = date.fromisoformat(detection)
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    rows = []
    for res in data.get("Results", []):
        for v in res.get("Vulnerabilities") or []:
            sev = v.get("Severity", "UNKNOWN")
            rows.append([
                v["VulnerabilityID"], sev, v.get("PkgName", ""), v.get("InstalledVersion", ""),
                v.get("FixedVersion", "") or "aucun correctif", res.get("Target", ""),
                responsable, (d0 + timedelta(days=DELAI_JOURS.get(sev, 90))).isoformat(), "A traiter",
            ])
    rows.sort(key=lambda r: (ORDRE.get(r[1], 9), r[0]))
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["CVE", "Severite", "Composant", "Version installee", "Version corrigee", "Fichier", "Responsable", "Echeance", "Statut"])
    w.writerows(rows)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
