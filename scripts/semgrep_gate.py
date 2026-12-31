#!/usr/bin/env python3
"""Barriere Semgrep : echoue si une alerte est en severite ERROR
ou si son impact (metadonnee de la regle) est HIGH ou CRITICAL."""
import json
import sys

BLOCK_IMPACT = {"HIGH", "CRITICAL"}


def main(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    blocking = []
    for r in data.get("results", []):
        sev = r["extra"].get("severity", "").upper()
        impact = str(r["extra"].get("metadata", {}).get("impact", "")).upper()
        if sev == "ERROR" or impact in BLOCK_IMPACT:
            blocking.append((sev, impact, r["path"], r["start"]["line"], r["check_id"].split(".")[-1]))
    total = len(data.get("results", []))
    print(f"Semgrep : {total} alerte(s), {len(blocking)} bloquante(s) (severite ERROR ou impact HIGH/CRITICAL)")
    for sev, impact, p, line, rule in blocking:
        print(f"  [{sev} / impact {impact or '-'}] {p}:{line}  {rule}")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
