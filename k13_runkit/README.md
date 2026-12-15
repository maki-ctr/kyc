# K-13 run kit

One file per case: prompt P1, then the tier table, then the case, always in that order. Paste a whole file into a fresh Claude chat as the first message; don't add or change anything. The expected answers are left out on purpose.

The files are generated from `docs/K-13_ai_test_set.md` (prompt P1), `data/tier_table.json` and `data/k13_cases.json` by `scripts/k13_runkit.py`, so a change to any of them means regenerating the kit, and a change to the prompt makes it P2 and forces a re-run.
