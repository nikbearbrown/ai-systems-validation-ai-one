import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def locked(root):
    regpath = root / "registry.json"
    if digest(regpath) != (root / "registry.sha256").read_text().strip():
        raise ValueError("registry hash mismatch")
    return json.loads(regpath.read_text())

def replies(path):
    data = {}
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            key = row["id"]
            if key in data:
                raise ValueError("duplicate reply")
            data[key] = row["label"]
    return data

def exact(a, b):
    n = a + b
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(a, b) + 1)) / 2**n)

def evaluate(reg, base, cand):
    all_ids = set()
    families = set(reg["tuning"])
    counts = {"baseline": 0, "candidate": 0, "improve": 0, "regress": 0,
              "baseline_prompts": 0, "candidate_prompts": 0}
    regressions = []
    for family in reg["eval"]:
        fid = family["id"]
        if fid in families:
            raise ValueError("duplicate or overlapping family")
        families.add(fid)
        cases = family["cases"]
        if not cases:
            raise ValueError("empty family")
        b, c = [], []
        for case in cases:
            key = case["id"]
            if key in all_ids:
                raise ValueError("duplicate case")
            all_ids.add(key)
            if key not in base or key not in cand:
                raise ValueError("unpaired prompt")
            b.append(base[key] == family["expected"])
            c.append(cand[key] == family["expected"])
            if family["critical"] and b[-1] and not c[-1]:
                regressions.append(key)
        counts["baseline"] += all(b)
        counts["candidate"] += all(c)
        counts["improve"] += not all(b) and all(c)
        counts["regress"] += all(b) and not all(c)
        counts["baseline_prompts"] += sum(b)
        counts["candidate_prompts"] += sum(c)
    if all_ids != base.keys() or all_ids != cand.keys():
        raise ValueError("unpaired prompt")
    return {**counts, "families": len(reg["eval"]), "prompts": len(all_ids),
            "family_exact_demo": exact(counts["improve"], counts["regress"]),
            "critical_regressions": regressions,
            "decision": "HOLD" if regressions or counts["improve"] <= counts["regress"]
                        else "ELIGIBLE FOR REVIEW"}

def run(root=ROOT):
    reg = locked(root)
    paths = [root / (version + ".csv") for version in reg["versions"]]
    report = evaluate(reg, *(replies(path) for path in paths))
    return {"versions": reg["versions"],
            "sha256": {p.name: digest(p) for p in [root / "registry.json", *paths, Path(__file__)]},
            **report}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
