# K-15 DORA note: the model service behind the Analyst view

*Personal project with a fictional bank (kycBank). Not legal advice. As of 16 Dec 2026. Builds on K-14 section 4 and settles its second open point.*

**Bottom line.** kycBank treats KYC refresh as a critical or important function, so the model service that prepares refresh cases falls under DORA's strictest third-party rules: a full register entry, the Article 30(3) contract terms, a tested exit plan, incident classification and change control. The Analyst view is designed so the bank can switch model, or work by hand, without stopping refreshes.

**Assumption.** The model is reached through a cloud platform's EU region. The platform is the direct ICT third-party service provider; the model developer sits in its supply chain.

## 1. Is KYC refresh a critical or important function?

Article 3(22) counts a function as critical or important if its disruption would materially impair the entity's financial performance, or the soundness or continuity of its services, or if its failed or defective performance would materially impair continuing compliance with its authorisation and financial-services law. There is no official list: each entity assesses its own functions.

- **Compliance: yes.** AMLR Article 26 requires customer files to be kept up to date, at least yearly for higher-risk customers and at least every five years for the rest, plus updates when circumstances change (K-03). A refresh process that stops, or sets wrong tiers, puts the bank out of step with that duty across its customer base.
- **Continuity: partly.** Customers who don't refresh move through reminder, limits and restriction (D-21), so a long stoppage reaches current accounts.
- **Does the model service support the function?** Yes, while analysts rely on it to prepare cases. Manual review lowers the impact of an outage but doesn't change the classification; it is one of the exit routes (section 5).

**Conclusion:** KYC refresh is critical or important, and the model service supports it. The supervisor is told in good time before the contract is signed (Article 28(3)).

## 2. Before signing (Article 28(4))

| Check | For the model service |
| --- | --- |
| (a) Supports a critical or important function? | Yes (section 1) |
| (b) Supervisory conditions for contracting met? | Checked against kycBank's ICT third-party policy (Article 28(2), detailed in Delegated Regulation 2024/1773) |
| (c) Risks, including concentration | If kycBank's core systems already run on the same platform, the model deepens that dependency (Article 29). Recorded, and one reason the second model comes from another developer |
| (d) Due diligence | Data location and retention; whether prompts or outputs are used for training; audit reports and certifications; model retirement policy; incident notice commitments |
| (e) Conflicts of interest | None expected; the check is recorded |

## 3. Register of information (Implementing Regulation 2024/2956)

| Template | What kycBank records, among other fields |
| --- | --- |
| B_02.01, B_02.02 | The contract with the platform: service type, dates, notice periods, where data is processed and stored, data sensitivity, level of reliance |
| B_05.01 | The platform as direct provider |
| B_05.02 | The model developer in the platform's supply chain |
| B_06.01 | The function "KYC refresh", marked critical or important, with the reason (AMLR Article 26) and its recovery objectives |
| B_07.01 | Substitutability, date of the last audit, exit plan in place (yes), reintegration possible (yes, manual review), alternative provider identified (the second model) |

The register is reported to the supervisor at least once a year.

## 4. Contract terms (Article 30)

**Every ICT contract (Article 30(2)), the points that matter for a model service:**

- Where data is processed and stored (EU only), with advance notice of any change (b).
- Protection of data, which kycBank reads as including no use of its prompts or outputs to train models (c).
- Access to, return and deletion of data when the contract ends or the provider fails (d).
- Help during an incident at no extra cost or at a cost fixed in advance (f).
- Termination rights and minimum notice periods (h).

**Extra terms because the function is critical or important (Article 30(3)):**

- Service levels with numbers: availability, response time, error rate (a).
- Advance notice of anything that could affect delivery. For a model this includes retiring a version or changing its behaviour (b).
- Business continuity plans that the provider implements and tests (c).
- Access, inspection and audit rights. For a large platform, pooled audits or independent reports can serve where a direct audit would touch other clients' data (e).
- A transition period on exit during which the service continues (f).
- Threat-led penetration testing (d) applies only if kycBank is required to run it.

A standard self-service API agreement may not give these terms, so the service is bought under an enterprise agreement and each term is checked before go-live.

## 5. Exit plan (Article 28(8))

**Triggers:** the platform fails or stops the service; quality falls (a K-13 rerun fails); a model version is retired with no equivalent; either side ends the contract.

**Two routes, both kept ready:**

1. **Second model.** A model from a different developer, given the same prompt and tier table and held to the same K-13 pass rules. Run against K-13 once a year and before any switch.
2. **Back in house: manual review.** Analysts prepare cases as they did before the Analyst view. Slower but compliant; the escalation stages (D-21) give customers time, and the review backlog is the measure that triggers extra staff.

**Design rules that keep exit possible:**

- One interface between the Analyst view and any model, with no provider-specific features in the decision path.
- The prompt, the tier table and the K-13 cases are kycBank's own files, not stored with the provider.
- Logs (K-14 section 3) are kept in kycBank's own store.
- The plan is documented, tested at least once a year and reviewed after any major change.

## 6. Incidents (Articles 17 to 19)

**AI events to classify:**

| Event | What it harms |
| --- | --- |
| The model service is down | Availability |
| Wrong suggestions at scale after an unannounced model change | Integrity |
| A customer document steers the agent (the K-13 injection case) | Integrity |
| Customer data exposed through prompts or provider logs | Confidentiality |

**When an incident is major** (Delegated Regulation 2024/1772): it affects critical services, which any incident here does, and either involves successful malicious unauthorised access that may lead to data loss, or crosses the materiality thresholds of two or more criteria: clients, counterparties and transactions affected; reputational impact; duration and downtime; geographical spread; data losses; economic impact. Recurring incidents that aren't major one by one can be major together.

**Deadlines for a major incident** (Delegated Regulation 2025/301): initial notification within 4 hours of classifying it as major and no later than 24 hours after detecting it; intermediate report within 72 hours of the initial notification; final report within one month of the last intermediate report.

**Example.** The model service is down for half a working day; analysts switch to manual review; no customer is affected and no data is touched. It affects a critical service, but on these facts it crosses at most the duration criterion, so it is recorded and classified as not major, and watched for recurrence.

**Judgement call:** systematic wrong suggestions after a silent model change may not look like an ICT incident at first. kycBank treats it as one, because it damages the integrity of the case data analysts rely on.

## 7. A model change is a controlled change

ICT change management (Delegated Regulation 2024/1774, Article 17) applies to the model as to any other system:

- Exact model versions are pinned; no aliases that can move to a new version.
- Any change of model version, prompt or tier table reruns K-13: three runs, the same pass rules, and no rule worse than before.
- The result and the sign-off are logged (K-14 section 3); the previous version stays ready for rollback.

## Open points

- Before using section 3 as a template, check the field lists against the EBA data point model.
- If AMLA's final standards change refresh cycles, revisit section 1.

## Sources

- [DORA, Regulation (EU) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj)
- [DORA Article 28 text](https://www.digital-operational-resilience-act.com/Article_28.html)
- [DORA Article 30 text](https://www.digital-operational-resilience-act.com/Article_30.html)
- [EIOPA Q&A DORA001-2622: no official list of critical or important functions](https://www.eiopa.europa.eu/qa-regulation/questions-and-answers-database/dora001-2622_cs)
- [Implementing Regulation (EU) 2024/2956: register of information](https://eur-lex.europa.eu/eli/reg_impl/2024/2956/oj)
- [EBA data point model for the register of information](https://www.eba.europa.eu/sites/default/files/2025-04/035dd2b6-c7e3-4c7d-954f-6ffd41903de2/Data%20Model%20for%20DORA%20RoI.pdf)
- [Delegated Regulation (EU) 2024/1772: incident classification](https://eur-lex.europa.eu/eli/reg_del/2024/1772/oj)
- [FMA: DORA ICT-related incidents, criteria and deadlines](https://www.fma.gv.at/en/dora-ict-related-incidents/)
- [Springlex: RTS 2024/1774, Article 17 ICT change management](https://www.springlex.eu/en/packages/dora/rts-rmf-regulation/article-17/)
