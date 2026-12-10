# Duplicate folds in the archive (v0, 2026-12-10). Files are kept; count each group once.
Checked: every fold in plateau2*/ and best_ring32_270.json, by sha256 of the coordinates (dupcheck below).
| coords sha256 (first 12) | files | count as |
|---|---|---|
| 4af38a035526 | best_ring32_270.json, plateau270/p270_w50_t2_warm.json | ONE 270 fold. So the 270 plateau holds 5 distinct folds, not 6. |
Re-run: python3 -c "import json,glob,hashlib,collections;h=collections.defaultdict(list);[h[hashlib.sha256(json.dumps(json.load(open(f))['coords']).encode()).hexdigest()[:12]].append(f) for f in sorted(glob.glob('plateau2*/*.json'))+['best_ring32_270.json']];[print(k,v) for k,v in h.items() if len(v)>1]"
Known-bad for the check: a copy of any fold saved under a new name must show up as a pair (tested 2026-12-10 with a temporary copy, removed after).
