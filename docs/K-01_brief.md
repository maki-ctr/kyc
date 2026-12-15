# K-01 Brief: kycBank Onboarding and KYC Refresh

*Personal project by Malick Manso with a fictional bank. Not client work. Brief revision 3, 15 Dec 2026. Revision 2 (14 Dec) refocused on Keep Current (D-18); revision 3 applies the review of 15 Dec: budget, priorities, test scope, ethics and use in the job search (D-28 to D-30). Brief revisions are not release numbers.*

## Goal

Show, with a clickable prototype and measured tests, how a Belgian retail bank could keep customers' due-diligence files current under the EU AML Regulation, which applies from 10 July 2027, in a way customers finish and trust. The product is **Keep Current**: one engine that knows what each file holds, asks only for what is missing or expired, and reaches people through a channel they can trust. It has two entry points: an existing customer whose review is due (the lead journey), and a non-EU newcomer who opens with a partial file and completes it when the residence card arrives. Flow 3 (offline) is a channel of the refresh journey, not a third entry point.

Why this focus: every bank must bring existing files up to the new standard on a risk basis, most Belgian banks surveyed expect KYC workload to rise by 10 to 20%, customers lose access when a refresh request goes unanswered, and "confirm your details" is a standard phishing lure. Opening an account online is already served for EEA residents. The product question is what each due-diligence tier means for the customer's journey, not how risk is scored.

It rebuilds the job of PreBank (2016), a mobile app to pre-open a bank account, to 2027 rules. PreBank collected data and booked a branch visit; it had no tiering, no "why we ask", no consent wording and no refresh flow (see the Phase 1 reconstruction).

## Personas

**Rafael, the newcomer in the waiting period (flow 1).** 34, software tester from Brazil, arrived in Leuven three weeks ago on a single permit. Speaks Portuguese and English. Has a passport, an employment contract and a rental contract; his residence card is not issued yet. Needs a Belgian account before his first salary and to pay the rental deposit.
- Problem (to confirm in interviews): he doesn't know which documents each bank wants; the fast online route needs itsme, which he can't set up yet; questions about income and where his money comes from feel intrusive when nobody explains them.

**Martine, the existing customer (flow 2).** 52, customer for 14 years, banks on her phone. Gets a message: "please update your details".
- Problem (assumed, labelled): the request asks for everything again, the deadline and the consequence of missing it are unclear, she can't tell whether the message is really from her bank, and although she does all her other banking on her phone, the refresh sends her to a form or a branch.

**Jos, the offline customer (flow 3, v1.0).** 78, customer for 40 years, no online banking; his branch closed. Gets a letter asking him to update his details.
- Problem (assumed, labelled): he can't tell whether the letter is real, has no app, and the nearest branch is far.

All three personas are illustrative. Their problems are hypotheses until the interviews (K-05) and usability tests (K-08).

## Who else cares

| Stakeholder | What they need |
| --- | --- |
| KYC operations team | Fewer incomplete files, fewer manual reminders |
| Compliance | A traceable reason for each tier decision |
| Digital channel product owner | Higher completion rate on mobile |
| KYC analyst | Cases prepared with sources, so a review takes minutes, not hours (Analyst view, D-24) |

## Evidence so far

- Desk research (K-02): at KBC the documents route for a newcomer is 8 steps with 3 to 6 uploads and a branch visit; itsme, the 6-minute route, needs a Belgian eID or an existing Belgian bank. Myria reports employers refusing to pay salaries into non-Belgian accounts.
- Rules (K-03): AMLR Articles 22, 25, 26, 33, 34 and 76; AMLA final draft CDD standards of 30 Sep 2026.
- Belgian market research, 13 Dec 2026 ("kycBank: Belgian market research and product direction"): more than 1.6 million people in Belgium don't bank online; branches fell to 2,865 in 2025; itsme has 8 million users; EU wallets due by the end of 2026.

## Success measures

1. Interviews: five by v1.0 (21 Feb 2027), at least three by v0.2 (31 Jan 2027). The five are two existing customers who received a refresh request (one aged 70 or older), two non-EU newcomers and one KYC operations person; the three for v0.2 are the two existing customers and one newcomer or KYC operations person (Must). Interviews four and five are Should.
    - Recruitment: own network and LinkedIn for existing customers; the pro bono anchor organisation (recency plan, Move 3) and expat groups for newcomers; former banking colleagues on LinkedIn for KYC operations.
    - If fewer than three happen by 31 Jan, v0.2 ships and the whole measure moves to v1.0.
    - Fallbacks, decided on 24 Jan 2027: no KYC operations person means a compliance consultant, or desk research on published AMLA and EBA material labelled as such; fewer than two newcomers means their interviews move to v1.0 and flow 1's problem stays a labelled hypothesis.
2. Usability tests with synthetic identities: five people on flow 2 (Must), three on flow 1 (Should), measuring completion rate, time to complete and hesitation points; a paper walk-through of flow 3 with two people aged 65 or older (Could); for the Analyst view, a heuristic review, plus a walkthrough with someone who has KYC or compliance experience if one is available. That is ten sessions at about 45 minutes each, notes included, so about 7.5 hours.
3. Flow 1 against the current state: steps, documents and fields compared with K-02.
4. Flow 2 against a full re-onboarding: fields the customer must touch when only expired items are asked for; share finished on the first attempt; share finished without a branch visit.
5. Pilot KPIs for the Analyst view (K-12) and an AI behaviour test set run against a live model (K-13).
6. Optional: original PreBank against flow 1.

## Scope

**In:** current-state journey map from public bank pages; illustrative tier table; flows 1 and 2 clickable end to end; a no-link notice with reference code and staged escalation; digital identity first with a recorded photo fallback; "why we ask" on every question; data-use screen; pilot KPI sheet (K-12) and AI behaviour test set (K-13) in v0.2; offline route and Analyst view in v1.0; usability test and one iteration; a WCAG 2.2 AA check of every flow; English, with French and Dutch shipped as drafts labelled "not yet reviewed by a fluent speaker" (D-29).

**Out:** real identity checks, real screening, real bank systems, a live AI model inside the prototype (K-13 runs separately on synthetic cases), storage of any data, personal documents of test users, a business-customer flow, a Mozambique version (dropped 13 Dec 2026).

## Constraints

- "Prototype" and the kycBank name on every screen. No real bank names or logos in the prototype.
- The identity step is simulated and labelled.
- The tier table is labelled "illustrative" on screen and in the case study.
- No data leaves the browser.
- Budget: about 38 hours (35 to 40) of Malick's time in weeks 3 to 12 of the recency plan, 14 Dec 2026 to 21 Feb 2027 (D-28). That is most of the plan's 4 to 6 hours a week, so when a week is tight, cut in the order below before taking hours from the other moves.

## Priorities and cut order (D-28)

| Priority | Items |
| --- | --- |
| Must | Flow 2 (built); K-12 (written); K-13 run and written up; a minimal Analyst view (one scripted case and the KPI panel); three interviews; usability test of flow 2 with five people; the kycBank case study; the December build-log post |
| Should | Flow 1 rework for the waiting period; interviews four and five; usability test of flow 1; French draft; WCAG check |
| Could | Flow 3 (offline) and its paper test; Dutch draft; the video |

Cut order if a week slips: the video, then the Dutch draft, then flow 3, then the flow 1 rework. If still over: the flow 1 usability test, then interviews four and five, then the French draft, then the WCAG check narrows to flow 2. Must items are never cut; their dates move instead.

## Research and test ethics (D-30)

- Interviews follow the K-05 consent script: read aloud, written notes without names, recording only after a yes.
- Notes and quotes use participant codes (P1 to P5). No names, contact details or documents of participants go in the repo; any recording is deleted once the synthesis is written.
- Usability tests use the synthetic identities in the prototype (Martine, Rafael, Jos). Participants never enter their own details or documents.

## Use in the job search

| When | What | Where |
| --- | --- | --- |
| By 31 Dec 2026 | Build-log post: why refresh rather than opening, with screenshots of the no-link notice and the escalation stages | LinkedIn |
| v0.2, 31 Jan 2027 | Post on the K-13 finding and the change made because of it | LinkedIn |
| After v0.2, early Feb 2027 | Add the kycBank line to both CV masters, then rerun the CV builder's honesty checks | CV (in the CV chat) |
| v1.0, 21 Feb 2027 | Case study and 90-second video; repo made public and Pages switched on first | LinkedIn Featured, CV header link, kyc.malickmanso.com |
| From now | 90-second interview story: the problem, one decision with its trade-off, the test finding | Interviews |

CV line under Projects: "kycBank (personal project): KYC refresh prototype for a fictional Belgian bank under the EU AML Regulation; defined pilot KPIs and an AI behaviour test set."

## Releases

| Release | Date | Contents |
| --- | --- | --- |
| v0.1 | Sun 10 Jan 2027 | Packaging of documents already written: brief revision 3 (15 Dec), journey map, rule notes, tier table, interview guide |
| v0.2 | Sun 31 Jan 2027 | Flow 2 as Keep Current (built 14 Dec); K-12; K-13 run and written up; at least three interviews and their synthesis; flow 1 reworked for the waiting period (Should; moves to v1.0 if cut) |
| v1.0 | Sun 21 Feb 2027 | Minimal Analyst view with the KPI panel; usability test of flow 2, iteration, release notes, case study; French draft (Should); Dutch draft, offline route (flow 3) and video if the budget holds (Could) |

After v1.0: joint-account status (moved out of v1.0 by D-27 to keep the budget).
