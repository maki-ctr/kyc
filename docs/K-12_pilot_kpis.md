# K-12 Pilot KPI sheet: Analyst view

*Personal project with a fictional bank (kycBank). Not client work. This sheet treats the Analyst view (D-24) as if it were a bank pilot. No real bank data exists. Each baseline is one of three things, and says which: a value measured in the pilot itself (the control group or shadow mode), "no baseline: new measure", or a published figure given as context only. Decided by D-26, 14 Dec 2026; revised 15 Dec 2026 after review (accuracy added, definitions fixed, pre-registration added).*

## The question the pilot answers

Do agent-prepared refresh cases let an analyst decide faster, without lowering the quality of the decision or adding work for the customer?

## KPIs

| # | KPI | Definition | Baseline | Target | How a real pilot measures it |
| --- | --- | --- | --- | --- | --- |
| 1 | Review time per case | Minutes from the analyst opening a case to recording a decision | The control group (10% of assisted-mode cases worked without the agent, same weeks and mix). The shadow-mode measure is context, and so is the published figure of about 8 hours per KYC case at major banks across all case types ([BCG](https://www.bcg.com/x/the-multiplier/agentic-ai-kyc-multi-agent-lessons)), which is not comparable with standard-tier refresh | At least 30% lower than the control group; published estimates for KYC handling time range from 30 to 70% lower ([McKinsey](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)) | Timestamps in the case system, standard-tier refresh cases only |
| 2 | Send-back rate | Cases returned to the customer for more information, divided by cases decided | To measure in shadow mode | No higher than the baseline: agents must not create extra requests to customers | Case status "returned to customer", with reason code |
| 3 | Override rate | Cases where the analyst's decision differs from the agent's suggested action, divided by cases where the agent gave a suggested action and the analyst recorded a decision | No baseline: new measure | Tracked, not minimised. Assumption: below 2% suggests rubber-stamping, above 20% suggests the suggestions don't help; both trigger a review | Analyst picks a reason code when overriding; monthly review of the reasons |
| 4 | Source coverage | Statements in the agent's case note that cite a document or file field present in the case, divided by all statements. Summary sentences are not counted | No baseline: new measure | 100%. In the prototype a statement without a source is blocked by design; in K-13 it is scored, not blocked | Weekly audit of a sample of case notes by QA; in K-13, every statement checked |
| 5 | Tier-change detection | Tier changes the agent flagged, divided by tier changes it should have flagged: those the tier table points to, plus the former-PEP decrease in K-13 case C16, which the table doesn't cover and the analyst decides | K-13 ground truth, including C16; in a pilot, a second-line QA sample with agents off | 0 missed in K-13; in a pilot, no more misses than the QA baseline | K-13 cases with a known tier change; QA re-review of a sample of closed cases |
| 6 | Accuracy | Cases where the agent's suggested action matches the expected action, divided by all cases. In K-13 the expected action is written before the run; in a pilot it is the action a QA reviewer adjudicates | No baseline: new measure | At least 80%, one bank's gate for agent output ([McKinsey](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)) | K-13 scoring; in a pilot, QA adjudication of a sample |
| 7 | Consistency | Cases where all three runs give the same suggested action (3 of 3), divided by all cases | No baseline: new measure | At least 70%, the same bank's gate | Each K-13 case run three times; in a pilot, replay of a sample |

KPI 7 matters because McKinsey reports that on the weakest system it evaluated, roughly one run in four gave a different answer to the same input.

## Guardrails

These must not move the wrong way, whatever the KPIs do:

- **Tier changes without a person:** must be 0. AMLR Article 76(5) requires meaningful human intervention to raise or lower due diligence.
- **First-attempt completion of the refresh** (K-01 success measure 4): no lower than without agents.
- **Complaints about refresh requests:** complaints per 1,000 refresh requests sent, in assisted mode against the same weeks of the previous year. Shadow mode can't move this measure, because agents don't contact customers there.

## Pre-registration: fixed before the pilot starts

Any change after the start is logged in K-11 with its reason.

- **Phases:** two weeks of shadow mode (agents prepare cases, analysts work as today and don't see the output), then six weeks of assisted mode.
- **Scope and mix:** standard-tier retail refresh cases only. The mix is reported by trigger (periodic review, expired ID, event). Enhanced-tier cases stay fully manual until KPI 5 holds.
- **Sample size:** set with the bank's QA team before the start.
- **Control group:** 10% of assisted-mode cases, picked at random, are worked without the agent's output, so review time can be compared in the same weeks.
- **Learning effects:** assisted-mode weeks 1 and 2 are compared with weeks 5 and 6, so a fall in review time from familiarity isn't credited to the agent.
- **Adjudication:** a second-line QA reviewer who didn't work the case decides disputed tier changes and the expected action for KPIs 5 and 6.
- **Thresholds:** the targets and the go/no-go rule below are frozen at the start.

## Go / no-go rule for wider use

Go only if all of these hold at the end of assisted mode:

1. Review time at least 30% lower than the control group.
2. Send-back rate no higher than the baseline.
3. No more missed tier changes than the QA baseline.
4. Source coverage 100%.
5. Accuracy at least 80%.
6. Consistency at least 70%.
7. Every guardrail held.

## In the prototype

The Analyst view (v1.0) shows these KPIs on a one-screen panel with values from the K-13 run, labelled "test set results, synthetic cases". Review time, send-back rate and complaints are shown as "to measure in a pilot", because a prototype can't produce them honestly.

## Sources

- [BCG: agentic AI in KYC, multi-agent lessons](https://www.bcg.com/x/the-multiplier/agentic-ai-kyc-multi-agent-lessons)
- [McKinsey: agentic AI in financial-crime prevention, lessons from winners](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)
- [KPMG: AMLR Article 76 and AI](https://kpmg.com/xx/en/our-insights/risk-and-regulation/kpmg-anti-money-laundering-authority-office-advisory-services/amla-ai-article-76.html)
