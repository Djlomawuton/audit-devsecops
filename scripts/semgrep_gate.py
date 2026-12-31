#!/usr/bin/env python3
"""Barriere Semgrep : echoue si une alerte est en severite ERROR ou si son impact
(metadonnee de la regle) est HIGH ou CRITICAL, sauf derogation valide.
Derogations : .github/pipeline/semgrep-derogations.txt, une ligne par derogation :
  ID | regle (fin de l'identifiant) | fichier | ligne | echeance AAAA-MM-JJ | justification
Une derogation expiree, ou dont la ligne a change, ne s'applique plus."""
import json
import os
import sys
from datetime import date

BLOCK_IMPACT = {"HIGH", "CRITICAL"}
DEROG_FILE = ".github/pipeline/semgrep-derogations.txt"


def load_derogations(path=DEROG_FILE):
    out = []
    if not os.path.exists(path):
        return out
    for raw in open(path, encoding="utf-8"):
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        did, rule, fpath, line, expiry, *why = [x.strip() for x in raw.split("|")]
        out.append({"id": did, "rule": rule, "path": fpath, "line": int(line),
                    "expiry": date.fromisoformat(expiry), "why": " | ".join(why)})
    return out


def main(report, derog_path=DEROG_FILE, today=None):
    today = today or date.today()
    derogs = load_derogations(derog_path)
    with open(report, encoding="utf-8") as f:
        data = json.load(f)
    blocking, waived = [], []
    for r in data.get("results", []):
        sev = r["extra"].get("severity", "").upper()
        impact = str(r["extra"].get("metadata", {}).get("impact", "")).upper()
        if not (sev == "ERROR" or impact in BLOCK_IMPACT):
            continue
        item = (sev, impact, r["path"], r["start"]["line"], r["check_id"].split(".")[-1])
        d = next((d for d in derogs if r["check_id"].endswith(d["rule"]) and r["path"] == d["path"]
                  and r["start"]["line"] == d["line"] and d["expiry"] >= today), None)
        (waived if d else blocking).append(item + ((d["id"],) if d else ()))
    total = len(data.get("results", []))
    print(f"Semgrep : {total} alerte(s), {len(blocking)} bloquante(s), {len(waived)} derogation(s) appliquee(s)")
    for sev, impact, p, line, rule, *_ in blocking:
        print(f"  BLOQUANT [{sev} / impact {impact or '-'}] {p}:{line}  {rule}")
    for sev, impact, p, line, rule, did in waived:
        print(f"  DEROGATION {did} [{sev} / impact {impact or '-'}] {p}:{line}  {rule}")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
