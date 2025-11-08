#!/usr/bin/env python3
"""Normalize the food DB: merge aliases, strip parentheticals and write normalized JSON.

Output: experiments/food_data_base_normalized.json
"""
import json
import re
from pathlib import Path
from collections import defaultdict


DB_IN = Path("experiments/food_data_base.json")
DB_OUT = Path("experiments/food_data_base_normalized.json")


def canonical_name(name: str) -> str:
    # remove parentheticals and extra whitespace
    n = re.sub(r"\s*\(.*?\)", "", name).strip()
    # collapse multiple spaces
    n = re.sub(r"\s+", " ", n)
    # map some common variants to canonical forms
    mapping = {
        "pekannusskerne oder walnüsse": "Pekannusskerne",
        "pekannusskerne": "Pekannusskerne",
        "limette": "Limette",
        "kichererbsennudeln": "Kichererbsennudeln",
        "blumenkohl": "Blumenkohl",
        "petersilie": "Petersilie",
        "kohlrabi": "Kohlrabi",
        "muskatnuss": "Muskatnuss",
        "ei": "Ei",
        "geriebener emmentaler": "Geriebener Emmentaler",
    }
    key = n.lower()
    # normalize some German diacritics/spacing
    key = key.replace("(oder", "")
    key = key.replace("%", "")
    key = key.strip()
    # try mapping by prefix
    if key in mapping:
        return mapping[key]
    # try startswith mapping
    for k, v in mapping.items():
        if key.startswith(k):
            return v
    # default: title-case single words, keep others as trimmed original
    return n


def merge_entries(entries):
    # entries: list of dicts with keys calories, protein, carbs, fat
    summed = defaultdict(float)
    count = 0
    for e in entries:
        try:
            summed['calories'] += float(e.get('calories', 0))
            summed['protein'] += float(e.get('protein', 0))
            summed['carbs'] += float(e.get('carbs', 0))
            summed['fat'] += float(e.get('fat', 0))
            count += 1
        except Exception:
            continue
    if count == 0:
        return {'calories': 0.0, 'protein': 0.0, 'carbs': 0.0, 'fat': 0.0}
    return {k: round(v / count, 1) for k, v in summed.items()}


def main():
    if not DB_IN.exists():
        print("Input DB not found:", DB_IN)
        return
    data = json.loads(DB_IN.read_text(encoding='utf-8'))
    per100 = data.get('per100', {})

    buckets = defaultdict(list)
    originals = {}
    for name, vals in per100.items():
        cname = canonical_name(name)
        buckets[cname].append(vals)
        originals.setdefault(cname, []).append(name)

    out = {'per100': {}}
    for cname, vals in buckets.items():
        merged = merge_entries(vals)
        out['per100'][cname] = merged
        # attach metadata of aliases
        if len(originals.get(cname, [])) > 1:
            out['per100'][cname]['aliases'] = originals[cname]

    DB_OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2))
    print('Wrote normalized DB to', DB_OUT)


if __name__ == '__main__':
    main()
