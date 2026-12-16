# kycBank: Onboarding and KYC Refresh

A personal portfolio project by Malick Manso. **kycBank is a fictional bank. This is a prototype, not a real banking product and not client work.**

The prototype shows how a Belgian retail bank could open accounts remotely for newcomers (flow 1) and refresh existing customers' details (flow 2) under the EU AML Regulation, Regulation (EU) 2024/1624, which applies from 10 July 2027. It rebuilds the job of PreBank, a 2016 mobile account pre-opening app, to 2027 rules.

## What's here

| Path | Backlog item | Content |
| --- | --- | --- |
| docs/K-01_brief.md | K-01 | Goal, personas, success measures, scope |
| docs/K-02_current_state_journey.md | K-02 | Current newcomer journey at two Belgian banks, from public pages |
| docs/K-03_rule_notes.md | K-03 | AMLR Articles 22, 25, 26, 33, 34 and what they mean for the journey |
| data/tier_table.json | K-04 | Illustrative tier table: questions, "why we ask", tiers, next steps, test cases |
| docs/K-05_interview_guide.md | K-05 | Interview guide, consent wording, notes and synthesis templates |
| docs/K-11_decision_log.md | K-11 | Decisions with the option rejected |
| docs/K-12_pilot_kpis.md | K-12 | Pilot KPI sheet for the Analyst view |
| docs/K-13_ai_test_set.md | K-13 | AI behaviour test set: 18 synthetic cases, pass rules, scoring |
| data/k13_cases.json | K-13 | The 18 synthetic cases, frozen once the runs start |
| tests/k13_cases.test.js | K-13 | Checks every case against the tier table and the action order in prompt P1 |
| k13_runkit/ | K-13 | One paste-ready file per case: prompt P1, tier table, case |
| scripts/k13_runkit.py | K-13 | Builds the run kit from the spec, the tier table and the cases |
| docs/K-14_ai_act_dora_note.md | K-14 | EU AI Act and DORA note for the Analyst view |
| docs/K-15_dora_note.md | K-15 | DORA note: critical function, register entry, contract terms, exit plan, incidents, change control for the model service |
| index.html | | Landing page |
| open.html, js/flow1.js, css/app.css | K-06 | Flow 1: a newcomer opens an account (9 screens) |
| refresh.html, js/flow2.js | K-07 | Flow 2: an existing customer refreshes their details (5 screens) |
| data/flow2_profile.json | K-07 | Fictional customer on file for flow 2 |
| data/content.en.json | K-06, K-07 | All wording for both flows, English |
| js/tiers.js | K-06 | Tier decision used by the prototype |
| tests/tiers.test.js | K-04 | Checks the table and that every tier is reachable |

Run the check: `node tests/tiers.test.js`

Try it locally: `python3 -m http.server` in this folder, then open http://localhost:8000/open.html

## Ground rules

- Static HTML and JavaScript; no data leaves the browser; no real identity checks or screening.
- "Prototype" and "kycBank" on every screen; no real bank names or logos in the app.
- The tier table is illustrative, not any bank's risk model.

## Releases

- v0.1, 10 Jan 2027: brief, journey map, rule notes, tier table, interview guide
- v0.2, 31 Jan 2027: interviews; flow 1 and flow 2 clickable
- v1.0, 21 Feb 2027: usability test, iteration, case study
