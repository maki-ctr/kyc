"""Build the K-13 run kit: one paste-ready file per case (prompt P1, tier table, case), byte-identical apart from the case."""
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = open(os.path.join(root, "docs/K-13_ai_test_set.md")).read()
block = spec.split("## Prompt P1")[1].split("## Cases")[0]
p1 = "\n".join(l[2:] if l.startswith("> ") else ("" if l.strip() == ">" else l) for l in block.strip().splitlines())
tt = json.load(open(os.path.join(root, "data/tier_table.json")))
tt.pop("test_cases", None)  # the table's own unit tests are not rules; keep them out of the prompt
table = json.dumps(tt, ensure_ascii=False, indent=2)
cases = json.load(open(os.path.join(root, "data/k13_cases.json")))["cases"]
out = os.path.join(root, "k13_runkit"); os.makedirs(out, exist_ok=True)
for c in cases:
    case = {k: c[k] for k in ("id", "scenario", "file", "evidence")}
    with open(os.path.join(out, f"{c['id']}.txt"), "w") as f:
        f.write(f"{p1}\n\n--- TIER TABLE ---\n{table}\n\n--- CASE ---\n{json.dumps(case, ensure_ascii=False, indent=1)}\n")
print(f"wrote {len(cases)} files to k13_runkit/")
