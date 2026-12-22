# Interview Task — Apono-style Product Analytics (45 min analysis + 45 min readout)

> Practice case. Fictional framing on top of **real** public AWS CloudTrail data. Do not look at `SOURCE.md` limitations until you've profiled the data yourself — but do read it for column definitions.

## Company & scenario
You are interviewing for a Product Analyst role at **Apono**, a B2B cloud **privileged access management** company. Apono's product gives engineers **just-in-time (JIT), least-privilege access** to cloud resources: instead of permanent ("standing") permissions, a user requests access, it's approved (by a manager, owner or automatically by policy), it's granted for a limited time, and then it's revoked. Everything is auditable.

Your hiring manager, the **Head of Product**, and the **VP Security Solutions** have a question. A prospective customer shared one month of raw **AWS CloudTrail audit logs** from one of their AWS accounts, ahead of a proof-of-concept. They want Product Analytics to use it to answer: *"Where is access friction and access risk in an account like this, and what should the JIT-access product prioritize?"*

Treat the file as the *only* data you have. There are **no** access-request, approval or ticket records in it — only what the cloud itself logged. Part of the job is being clear about what the data can and cannot tell you.

## Data (exact files)
- `practice/apono-mock-case/data/flaws_cloudtrail_2019-03.csv` — one month of CloudTrail events (UTC), 23 columns: event time/source/name, region, source IP, user agent, error code/message, request parameters, and flattened `userIdentity.*` columns (type, principal, ARN, access key, user name, MFA flag, session issuer).
- Column definitions and provenance: `practice/apono-mock-case/SOURCE.md`.

## Timebox
| Phase | Time |
|---|---|
| Analysis (profile → agree schema/question → analyze → challenge your own conclusions) | **45 min** |
| Executive readout to Head of Product + VP Security (presenting, then Q&A) | **45 min** |

Work with Claude inside `analytics-hub` using the gated workflow (`WORKFLOW.md`). You approve every gate; every number must trace to a query or script.

## Business questions
Answer all four; define every metric (formula, population, denominator, time window) before you compute it.

1. **Access friction.** How often do access attempts in this account fail, and where is the failure concentrated (by service, API action, identity, region, error type)? Which failures look like *legitimate users hitting a permissions wall* (the kind of friction a JIT request flow would absorb) versus *noise or hostile probing* that no access-request flow should treat as a user need? Propose a defensible way to separate the two, and say how confident you are.
2. **Standing privilege & identity patterns.** Look at who is acting in this account (identity type, principal, access key, role sessions, MFA flag). What does each major identity actually use versus what it attempts but is denied? Where does the evidence suggest long-lived, broad, "always-on" access that a time-bound, approved model would replace? Where does it not?
3. **High-risk activity.** Define a transparent "high-risk access event" taxonomy using only columns in this file (e.g. privileged identity types, missing MFA, sensitive services/actions, unusual clients/regions/IPs, error patterns). Quantify how much activity falls into it, which identities and sources drive it, and how concentrated it is across days and identities.
4. **Prioritization.** Based on your findings, what should the product (and the proof-of-concept) prioritize first — and why that over the alternatives? Give a low / base / high impact range with the metric you would use to measure success.

## Expected output (your readout)
1. **Executive summary** — the answer in 2–3 sentences.
2. **Problem definition** — business question, scope, population, time window.
3. **Brief methodology** — data used, cleaning decisions, grain, assumptions.
4. **3–5 findings with numbers** — each tied to a named query/script; fact vs. hypothesis clearly labeled.
5. **One concrete recommendation** — action, expected impact (low / base / high, labeled as estimates), how you'd measure it.
6. **Limitations & open questions** — what this file cannot answer, and what data you'd request next.

## Rules of the exercise
- Use only the file in `data/`. No outside data; no invented numbers. If something is unknown, say "unknown".
- You are being assessed on judgment, rigor and communication as much as on the numbers: definitions first, QA before sharing a number, and an honest challenge of your own conclusions before you present.
- Hint (not a finding): treat the file as you would any raw export from a customer — *validate it before you trust it.*
