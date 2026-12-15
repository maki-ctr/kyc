# K-14 EU AI Act and DORA note: the Analyst view

*Personal project with a fictional bank (kycBank). Not legal advice. As of 15 Dec 2026. Covers the Analyst view (D-24): an AI agent prepares a KYC refresh case with sources, and an analyst decides.*

**Bottom line.** On today's reading the Analyst view is not a high-risk AI system under the AI Act. The controls that matter come from the AMLR, GDPR and DORA, and they ask for what a high-risk system would need anyway: a person who really decides, a complete log, and control over the model supplier. kycBank builds to that standard now.

## 1. Risk class under the AI Act

- **Not Annex III.** Point 5(b) makes AI that evaluates a person's creditworthiness or sets a credit score high-risk. A KYC refresh sets a due-diligence tier, not creditworthiness. The Commission's draft classification guidelines (May 2026) treat AML/CFT systems as usually outside 5(b), and say the fraud-detection exception doesn't cover them. If the agent's output ever fed a credit decision (an overdraft limit, say), the classification would have to be redone.
- **No biometrics.** Identity comes from itsme, eID or the EU wallet (D-20); the agent never compares faces.
- **What still applies:** AI literacy for the analysts (Article 4, kept by the Digital Omnibus as an organisational duty). Article 50 disclosure applies only if a customer-facing AI is added, which is out of scope.
- **Roles:** if kycBank builds the agent on a model API, it is both provider and deployer of the AI system; the model vendor carries the general-purpose model obligations.
- **Dates:** the Digital Omnibus (Regulation (EU) 2026/1744) moved Annex III high-risk obligations to 2 Dec 2027. The AMLR applies earlier, from 10 Jul 2027.

## 2. Human oversight

- **AMLR Article 76(5):** a decision to enter, refuse or end a relationship, or to raise or lower the level of due diligence, needs meaningful human intervention. A tier change is the last of these. The customer can also get an explanation and contest the decision.
- **GDPR Article 22:** a token sign-off doesn't count as human involvement. The reviewer needs the authority and competence to change the outcome, and must look at the relevant data.
- **What this means for the design:** the agent suggests and the analyst decides (D-24). Every agent statement carries its source. The analyst can confirm, override (with a reason) or send back for more information. An override rate near zero over a long period (K-12) is treated as a warning sign of rubber-stamping, not as success.

## 3. Logging

- **Per case, log:** model and prompt version; inputs as references, not copies of documents; each agent step and tool call; sources cited; the suggested outcome; the analyst's decision, any override reason, analyst ID and timestamps.
- **AI Act:** a high-risk deployer would keep logs for at least six months (Article 26(6)), and a bank would keep them within its financial-services documentation. kycBank meets this voluntarily.
- **DORA:** the ICT risk-management standards (Delegated Regulation 2024/1774, Article 12) require logging of access, change management and ICT operations. A prompt or model change therefore goes through change management and gets logged.
- **Data minimisation:** the case file follows AML record-keeping rules, so the AI log holds no more personal data than it needs (GDPR).

## 4. DORA: the model is an ICT third-party service

- The model API goes in the register of information (Article 28(3)), with contract terms under Article 30.
- Assumption: KYC refresh supports a critical or important function. If so, it also needs an exit strategy (Article 28(8)), meaning a second model or manual review.
- An outage, or wrong output at scale, is an ICT-related incident: classify it and report it if major (Articles 17–19). Fallback: analysts work the cases by hand, and the escalation stages (D-21) absorb the delay.
- A new model version is a change: rerun the K-13 test set and compare before switching.

## Open points

- Check the Commission's final high-risk guidelines against the May 2026 draft before v1.0.
- Confirm the critical-or-important-function assumption with a DORA reading, not by guess.

## Sources

- [EP Legislative Train: Digital Omnibus on AI](https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai)
- [DLA Piper: Digital Omnibus on AI, what changed](https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/digital-omnibus-on-ai)
- [DLA Piper: Commission draft guidelines on high-risk classification](https://www.dlapiper.com/en/insights/publications/2026/06/eu-commission-draft-guidelines-on-classification-of-high-risk-ai-systems-key-points)
- [AI Act Service Desk: Article 26](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-26)
- [KPMG: AMLR Article 76 and AI](https://kpmg.com/xx/en/our-insights/risk-and-regulation/kpmg-anti-money-laundering-authority-office-advisory-services/amla-ai-article-76.html)
- [AEPD: evaluating human intervention in automated decisions](https://www.aepd.es/en/press-and-communication/blog/evaluating-human-intervention-in-automated-decisions)
- [BaFin: DORA register of information](https://www.bafin.de/ref/19860272)
- [Springlex: RTS on ICT risk management, Article 12 Logging](https://www.springlex.eu/en/packages/dora/rts-rmf-regulation/article-12/)
