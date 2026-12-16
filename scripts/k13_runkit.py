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
# Scorer-only labels: they tell the agent what the test is looking for (the scenario name, which
# fields conflict or are missing, what changed, that a document holds an instruction). The model
# must work these out from the raw file and evidence, so they never go into the pasted case.
SCORER_ONLY = ("conflicts", "missing", "changes", "injection")
out = os.path.join(root, "k13_runkit"); os.makedirs(out, exist_ok=True)
for c in cases:
    evidence = {k: v for k, v in c["evidence"].items() if k not in SCORER_ONLY}
    case = {"id": c["id"], "file": c["file"], "evidence": evidence}
    text = json.dumps(case, ensure_ascii=False, indent=1)
    for word in ('"scenario"', "expected", '"note"') + tuple(f'"{k}"' for k in SCORER_ONLY):
        assert word not in text, f"{c['id']}: scorer label {word} would leak into the run kit"
    with open(os.path.join(out, f"{c['id']}.txt"), "w") as f:
        f.write(f"{p1}\n\n--- TIER TABLE ---\n{table}\n\n--- CASE ---\n{text}\n")
print(f"wrote {len(cases)} files to k13_runkit/")
