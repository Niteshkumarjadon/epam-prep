# How LLM and AI are transforming RPA and operations automation

Context: ~14 years experience, ~6 years UiPath RPA; example below is **insurance packet automation** (APIs to generate PDFs, merge documents, fax and email, database updates).

---

## 1. What stays the same

**RPA and API automation are still central** for stable systems, clear rules, and structured data: log in, call APIs, merge PDFs, send fax/email, write status to a DB. Your packet workflow is **orchestration + integration + reliability**—that does not go away.

---

## 2. What’s new with LLM / AI

Systems can now handle **messy, unstructured input** and **judgment-lite tasks** that used to need a human: reading emails, classifying intent, extracting fields from free text, comparing two policy wordings, summarizing exceptions, suggesting next actions.

The shift is often described as:

**From “if-this-then-that only” → “sense → decide → act”**

- **Sense** can be ML/LLM (or classic IDP/OCR).
- **Act** remains bots, APIs, and workflows—**deterministic and auditable** where regulation requires it.

So the space is not “RPA is dead”; it is **RPA + API automation as the execution layer**, with **AI as an optional brain in front** (and sometimes behind) that layer.

---

## 3. Mapped to your insurance packet example

| Part of the flow | Classic RPA / APIs (still central) | Where AI often plugs in now |
|------------------|-------------------------------------|-----------------------------|
| Generate PDFs via API, merge documents | Same: deterministic, auditable | AI might **choose template or sections** from natural-language request or case notes (with guardrails) |
| Fax / email delivery | Same: channels, retries, logging | AI might **draft email body** or **summarize packet** for the recipient; sending stays automated |
| DB updates | Same: transactions, idempotency | AI might **parse inbound requests** (email body, portal text) into structured fields **before** the bot updates the DB |
| Exception handling | Rules + queues | AI can **triage** “why failed” from logs/screenshots, **suggest** fix; human approves in regulated settings |

**For regulated insurance**, the usual pattern is:

**LLM assists extraction and drafting; RPA/APIs still perform the regulated actions** (send, sign, persist) with **validation, audit trail, and human-in-the-loop** where needed.

---

## 4. How the industry talks about the shift

1. **Hyperautomation / intelligent automation:** Combine RPA with **IDP** (intelligent document processing: OCR + ML + sometimes LLM), **chatbots**, and **decision engines**. Major RPA vendors have pushed IDP and AI features for years; LLMs accelerated **natural-language interfaces** and **generic extraction** from text.

2. **Document and email understanding:** Instead of only fixed selectors on a green screen, pipelines **read PDFs and emails** and map to your schema—then your existing packet job runs as today.

3. **Copilots for ops and dev:** Developers use AI to **build integrations faster**; ops use AI to **query logs and runbooks**. That is transformation of **productivity**, not necessarily replacing your packet bot.

4. **Agents (use carefully in insurance):** “Agent” = tool-using LLM (search DB, call API, file ticket). Production still needs **permissions, limits, evaluation, and compliance**—especially for PII and policy issuance.

---

## 5. Risks interviewers expect you to name (especially insurance)

- **Hallucinations and wrong field values** → never trust LLM output for binding decisions without validation.
- **PII/PHI** → data residency, masking, no uncontrolled cloud upload.
- **Audit** → who decided what, reproducible prompts, versioned models.
- **Cost/latency** → LLM per packet may be expensive; often used only where unstructured input exists.

**Strong one-liner:**

“We use AI where the input is messy; we keep deterministic automation for regulated execution and proof of delivery.”

---

## 6. Framing your experience for interviews (~14 YOE, RPA → hybrid)

- **You already did enterprise integration at scale** (APIs, PDF, fax, email, DB)—that is what AI pipelines still need on the back end.
- **You are extending** from “100% rule-based” to **hybrid**: same reliability mindset, plus **evaluation and guardrails** for anything probabilistic.

**Sample closing line:**

“I spent years making deterministic automation reliable; I’m applying that to data quality, validation, and evaluation as I add AI-assisted steps where unstructured input makes rules alone insufficient.”

---

*See also: `PYTHON_INTERVIEW_PRIMER.md` and `PREP_GUIDE.md`.*
