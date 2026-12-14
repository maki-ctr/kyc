# K-01 Brief: kycBank Onboarding and KYC Refresh

*Personal project by Malick Manso with a fictional bank. Not client work. Version 0.2, 14 Dec 2026: refocused on Keep Current after the Belgian market research (D-18).*

## Goal

Show, with a clickable prototype and measured tests, how a Belgian retail bank could keep customers' due-diligence files current under the EU AML Regulation, which applies from 10 July 2027, in a way customers finish and trust. The product is **Keep Current**: one engine that knows what each file holds, asks only for what is missing or expired, and reaches people through a channel they can trust. It has two entry points: an existing customer whose review is due (the lead journey), and a non-EU newcomer who opens with a partial file and completes it when the residence card arrives.

Why this focus: every bank must bring existing files up to the new standard on a risk basis, most Belgian banks surveyed expect KYC workload to rise by 10 to 20%, customers lose access when a refresh request goes unanswered, and "confirm your details" is a standard phishing lure. Opening an account online is already served for EEA residents. The product question is what each due-diligence tier means for the customer's journey, not how risk is scored.

It rebuilds the job of PreBank (2016), a mobile app to pre-open a bank account, to 2027 rules. PreBank collected data and booked a branch visit; it had no tiering, no "why we ask", no consent wording and no refresh flow (see the Phase 1 reconstruction).

## Personas

**Rafael, the newcomer in the waiting period (flow 1).** 34, software tester from Brazil, arrived in Leuven three weeks ago on a single permit. Speaks Portuguese and English. Has a passport, an employment contract and a rental contract; his residence card is not issued yet. Needs a Belgian account before his first salary and to pay the rental deposit.
- Problem (to confirm in interviews): he doesn't know which documents each bank wants; the fast online route needs itsme, which he can't set up yet; questions about income and where his money comes from feel intrusive when nobody explains them.

**Martine, the existing customer (flow 2).** 52, customer for 14 years, banks on her phone. Gets a message: "please update your details".
- Problem (assumed, labelled): the request asks for everything again, the deadline and the consequence of missing it are unclear, she can't tell whether the message is really from her bank, and she can't finish on her phone.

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

1. Five interviews by v0.2: two existing customers who received a refresh request (one aged 70 or older), two non-EU newcomers, one KYC operations person if reachable.
2. Usability test with five people on both flows: completion rate, time to complete, hesitation points.
3. Flow 1 against the current state: steps, documents and fields compared with K-02.
4. Flow 2 against a full re-onboarding: fields the customer must touch when only expired items are asked for; share finished on the first attempt; share finished without a branch visit.
5. Pilot KPIs for the Analyst view (K-12) and an AI behaviour test set run against a live model (K-13).
6. Optional: original PreBank against flow 1.

## Scope

**In:** current-state journey map from public bank pages; illustrative tier table; flows 1 and 2 clickable end to end; a no-link notice with reference code and staged escalation; digital identity first with a recorded photo fallback; "why we ask" on every question; data-use screen; pilot KPI sheet and AI behaviour test set in v0.2; offline route and Analyst view in v1.0; usability test and one iteration; English, French and Dutch.

**Out:** real identity checks, real screening, real bank systems, a live AI model, storage of any data, personal documents of test users, a business-customer flow, a Mozambique version (dropped 13 Dec 2026).

## Constraints

- "Prototype" and the kycBank name on every screen. No real bank names or logos in the prototype.
- The identity step is simulated and labelled.
- The tier table is labelled "illustrative" on screen and in the case study.
- No data leaves the browser.
- Budget: about 18 hours of Malick's time across weeks 3 to 12; Should items go first if a week is tight.

## Releases

| Release | Date | Contents |
| --- | --- | --- |
| v0.1 | Sun 10 Jan 2027 | Brief, journey map, rule notes, tier table, interview guide |
| v0.2 | Sun 31 Jan 2027 | Interviews and synthesis; flow 2 as Keep Current (no-link notice, escalation stages, digital ID first); flow 1 reworked for the waiting period; pilot KPI sheet (K-12) and AI behaviour test set (K-13) |
| v1.0 | Sun 21 Feb 2027 | Offline route (flow 3), Analyst view; French and Dutch; usability test, iteration, release notes, case study and video |

After v1.0: joint-account status (moved out of v1.0 by D-27 to keep the budget).
