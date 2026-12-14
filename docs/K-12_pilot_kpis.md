# K-12 Pilot KPI sheet: Analyst view

*Personal project with a fictional bank (kycBank). Not client work. This sheet treats the Analyst view (D-24) as if it were a bank pilot. No real bank data exists: every baseline is either a published figure or a value to measure, and says which. Decided by D-26, 14 Dec 2026.*

## The question the pilot answers

Do agent-prepared refresh cases let an analyst decide faster, without lowering the quality of the decision or adding work for the customer?

## KPIs

| # | KPI | Definition | Baseline | Target | How a real pilot measures it |
| --- | --- | --- | --- | --- | --- |
| 1 | Review time per case | Minutes from the analyst opening a case to recording a decision | To measure in shadow mode (agents off). Published reference: about 8 hours per KYC case at major banks, all case types ([BCG](https://www.bcg.com/x/the-multiplier/agentic-ai-kyc-multi-agent-lessons)) | 30% lower than the measured baseline at least; published estimates for KYC handling time range from 30 to 70% lower ([McKinsey](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)) | Timestamps in the case system, standard-tier refresh cases only, so the mix stays comparable |
| 2 | Send-back rate | Share of cases returned to the customer for more information | To measure in shadow mode | No higher than the baseline: agents must not create extra requests to customers | Case status "returned to customer", with reason code |
| 3 | Override rate | Share of cases where the analyst's decision differs from the agent's suggested action, with the reason | None: new measure | Tracked, not minimised. Assumption: below 2% suggests rubber-stamping, above 20% suggests the suggestions don't help; both trigger a review | Analyst picks a reason code when overriding; monthly review of the reasons |
| 4 | Source coverage | Share of statements in the agent's case note that cite a document or file field | None: new measure | 100%. A statement without a source is blocked by design (research doc, "Controls") | Weekly audit of a sample of case notes by the QA team |
| 5 | Tier-change detection | Tier changes the agent flagged, against tier changes it should have flagged under the tier table | Ground truth from the AI behaviour test set (K-13); in a pilot, from a second-line QA sample | 0 missed in K-13; in a pilot, no more misses than the QA baseline with agents off | K-13 cases with a known tier change; QA re-review of a sample of closed cases |
| 6 | Consistency | Share of repeat runs of the same case that give the same suggested action | None: new measure | At least 70%, with accuracy at least 80%: one bank's gate for agent output ([McKinsey](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)) | Each K-13 case run three times; in a pilot, replay of a sample of cases |

KPI 6 is added to the five in the market input because McKinsey reports that on the weakest evaluated system, roughly one run in four gave a different answer to the same input.

## Guardrails

These must not move the wrong way, whatever the KPIs do:

- **Tier changes without a person:** must be 0. AMLR Article 76(5) requires meaningful human intervention to raise or lower due diligence.
- **First-attempt completion of the refresh** (K-01 success measure 4): no lower than without agents.
- **Customer complaints about refresh requests:** no higher than the baseline.

## Pilot design

1. **Shadow mode, two weeks:** agents prepare cases but analysts work as today and don't see the output. This sets the baselines for KPIs 1 and 2 and lets QA score KPIs 4 to 6 without any effect on customers.
2. **Assisted mode:** analysts see the agent's case note and suggested action and decide.
3. **Scope:** standard-tier retail refresh cases only; enhanced-tier cases stay fully manual until KPI 5 holds.
4. **Sample size:** set with the bank's QA team before the start, not after.

## Go / no-go rule for wider use

Go only if all of these hold at the end of assisted mode: review time at least 30% lower; send-back rate no higher; no more missed tier changes than the QA baseline; source coverage 100%; consistency at least 70%; every guardrail held.

## In the prototype

The Analyst view (v1.0) shows these KPIs on a one-screen panel with values from the K-13 run, labelled "test set results, synthetic cases". Review-time and send-back figures are shown as "to measure in a pilot", because a prototype can't produce them honestly.

## Sources

- [BCG: agentic AI in KYC, multi-agent lessons](https://www.bcg.com/x/the-multiplier/agentic-ai-kyc-multi-agent-lessons)
- [McKinsey: agentic AI in financial-crime prevention, lessons from winners](https://www.mckinsey.com/capabilities/risk-and-resilience/our-insights/agentic-ai-in-financial-crime-prevention-lessons-from-winners)
- [KPMG: AMLR Article 76 and AI](https://kpmg.com/xx/en/our-insights/risk-and-regulation/kpmg-anti-money-laundering-authority-office-advisory-services/amla-ai-article-76.html)
