# PagarSaathi: evaluation questions and answers

These are the answers to what a mentor (Round 1) or a juror (Round 2) is most likely to ask, written in the founder's voice. Say them in your own words; don't read them out. Each answer is under 120 words.

Labels: **[TARGET]** marks a plan, not a result. Every fact is traced in the source table at the end.

**One number to get right on stage:** the live app gives **₹5,498** for the compound case (6 × ₹833 + 7 × ₹500 − ₹3,000), and so do the deck and the video. For one day (11–12 December) the live app showed ₹5,500. If anyone asks about it, say so plainly.

---

## Section 1 · The mentor's five questions (Round 1)

**1. Why did you build this?**
A daily-wage worker is paid in cash, by word of mouth. When he's short-paid, he has no record, so no proof, and the labour office starts by asking for numbers he doesn't have. India Labourline alone handled more than 3,600 wage cases in one year. I wanted the worker to say what happened in his own words and walk away with an exact figure, a message to the contractor, and a record that shows if anyone changes it.

**2. Will workers adopt it?**
I don't know yet. I won't pretend I do. Eight workers tried it, at Dadar West, Kalyan and Karjat: contract workers and domestic staff, on video, with consent. Their words aren't transcribed, so I claim no score. What I designed for is that a worker doesn't adopt an app; he talks. Most will meet it through a union volunteer or an NGO worker who holds the phone. That's assisted mode, and a union is the adopter I'm aiming at [TARGET].

**3. Is it feasible?**
It already runs. The live app is on the rules path: plain Python, no model, no key. It finishes 100 of 100 test conversations and 1,000 of 1,000 in the larger set. Voice in and out costs about ₹1.80 a conversation. The law comes from 200 sections cut from India Code and indexed locally. Nothing here depends on a model staying up.

**4. Is it usable?**
- It's voice-first: Wispr Flow on a laptop or iPhone, the phone mic everywhere else.
- Nine languages are offered, and the one chosen is held for the whole conversation.
- It asks one thing at a time, and only what's missing.
- It reads every number back, and nothing is calculated until he says yes.
- The weak spot is honest: off-script input could make the old model-based chat loop. That's why the live site runs the rules path only.

**5. How is it adoptable?**
Through organisations that already meet workers every day: a union, an NGO, a helpline. The worker never pays. A volunteer can run a case in a few minutes and leave the worker with a WhatsApp message, a complaint draft, district contacts and a sealed case. A labour officer or CA can check that record later at `/verify`. The first step is one pilot with one union: twenty workers, four weeks [TARGET].

---

## Section 2 · The jury's four criteria (Round 2)

### Problem and market opportunity

**What exactly is the problem?**
Wages agreed verbally, advances in cash, part payments on Saturday. When the worker is short-paid there's no written sum, so the contractor's word wins. The formal routes, the SAMADHAN portal and the labour office, start with structured numbers. Since November 2025 the labour codes are in force, and the OSH Code makes the principal employer liable when a contractor doesn't pay, at sites with fifty or more contract workers. The law is there. The worker's numbers aren't.

**How big is it?**
5.73 crore construction workers alone are registered with the state welfare boards (Ministry of Labour, January 2025). That's one sector, and only the registered part of it. India Labourline handled 3,600+ wage cases, about ₹8 crore, in one year. Those are only the people who found the number and stayed on the line.

**Why now?**
The repealed acts are gone: the Code on Wages and the OSH Code took over on 21 November 2025, so older tools now cite dead law. And speech in Indian languages works on a cheap phone today. Two years ago neither was true.

### Competitive edge and adoption potential

**Why won't WorkerSaathi or PagarBook build this?**
- They could build the chat in a week. The moat is underneath it.
- First, a rules engine that turns "kuch 5-6 mahine, hafte mein paanch din" into a confirmed number and finishes 1,000 of 1,000 test conversations with no model.
- Second, a law corpus cut from India Code with the repealed acts left out.
- PagarBook is the employer's ledger, with more than ten million downloads. It can't become the worker's evidence against that employer without changing sides.
- WorkerSaathi, on lablab.ai, is a legal-aid navigator. I haven't used it. They help a worker petition; we build the record a petition needs.

**Who adopts first, and why them?**
A union or labour NGO with field staff. They already sit with workers and rebuild these numbers by hand, on the phone, under pressure. We give them a calculated, sealed case in minutes. The ask is one pilot: twenty workers, four weeks [TARGET].

**What did the field test show?**
- Eight testers at three sites, on video, with consent: contract workers and domestic staff, not students. Their words aren't transcribed, so I claim no success rate.
- In the same weeks, real phrasings broke two things, and both are fixed:
  - a ₹2,000 monthly wage read as daily (₹24,000 instead of ₹1,200);
  - long sentences that lost their last clause, "nothing paid".

### Technical depth and relevance

**What does it cost you, and what do you charge?**
- On the rules path the model costs nothing. What's left is voice, about ₹1.80 a conversation.
- The target price is ₹5 a case, paid by the union, not the worker [TARGET]. That leaves about ₹3.20 before hosting [TARGET].
- With a model on every turn, one full conversation measured ₹13.08 (₹11.29 model, ₹1.79 voice). That's what the routing fixes: rules first, and the model only where the rules can't place a sentence. That routing isn't built yet.

**Where is the AI, and where isn't it?**
The model can tag what the worker said. It never adds, never cites from memory, and never decides the amount. Python does all the arithmetic, from real calendar dates where given. The law is retrieved, not generated. Each case is sealed with SHA-256, and `/verify` recomputes the hash. Today the live site runs the rules path only, so no model is in the loop at all.

**How do you know it's right?**
- 1,295 automated tests.
- The rules path passes 100/100 and 1,000/1,000.
- Seven anchor cases must never move: ₹5,498, ₹18,000, ₹5,000, ₹700, ₹2,100, ₹5,294, ₹1,900.
- On 38 phrasings written new, the rules finished 19 the first time. I publish that too.

### Risks and challenges

**What's the biggest risk?**
Real speech. Workers don't give four tidy numbers. The rules finished only half of new phrasings on the first try. The read-back catches a wrong number before any sum, but an unfinished conversation is a lost worker. The fix is the field videos turned into test cases, then a pilot.

**What if the model or the voice service fails?**
The live site already runs with no model. If Sarvam fails, recorded clips or the browser voice speak instead, one voice at a time. If there's no voice for the language, the line stays on screen.

**What can't you do?**
Enforce. The message is a request, and the complaint is a draft the worker files. The hash shows that a record changed, not that its facts are true. There's no trained model, and nine languages are verified, not twenty-two.

---

## Section 3 · The honesty questions

**1. How do you know the worker isn't lying?**
Today I don't, and the app doesn't claim to. It's a self-reported record: what he said, what he confirmed, sealed so it can't be quietly changed afterwards. When a dispute is raised, it gets corroborated the normal way, by the union, or by the contractor's own books. Under Section 59 of the Code on Wages, once a claim is filed, the employer has to prove the wages were paid. A corroborated attendance record is the next build [TARGET]. Nothing in the app proves attendance today.

**2. What is not built?**
- No trained model; the training plan is written, but the data isn't collected.
- The model-based chat can loop on off-script input, so it's behind a flag and the live site runs the rules path.
- Nine languages are verified, not twenty-two; Bhashini is the planned route.
- The last WhatsApp click is the worker's, because WhatsApp has no consumer API.
- Nothing is filed for him; the complaint is a draft.

**3. What happens if the contractor refuses?**
That's Stage Two, and the worker chooses it. The app gives him the labour commissioner office for his district, India Labourline (1800-833-9020), an NGO and a formal complaint, and offers a follow-up date in his phone calendar. If that fails, Stage Three is a court-ready draft and a 30-day reminder. Every contact comes from an official page; no number is invented.

---

## Where each answer comes from

| Fact | File |
|---|---|
| 8 testers, 3 sites, dates; words not transcribed; no verbatim quote in the log | `docs/FIELD_TEST_LOG.md` |
| India Labourline 3,600+ cases, about ₹8 crore | `PITCH_DECK.md` slide 3 |
| 5.73 crore registered BoCW workers | PIB, January 2025: https://pib.gov.in/PressReleasePage.aspx?PRID=2092732 |
| Codes in force 21 Nov 2025; OSH Code s.55(3); Code on Wages s.59 | `docs/JUDGE_QA.md` Q11–13; `CHAPTER.md` |
| Rules path 100/100, 1,000/1,000; 19 of 38 new phrasings | `test_runner_100.py`, `eval_runner.py`; `SCALING.md` §3 |
| about ₹1.80 voice; ₹13.08 per model conversation; routing not built | `SCALING.md` §1, §4; `PITCH_DECK.md` slide 10 |
| ₹5 a case, a pilot of 20 workers over 4 weeks | `docs/JUDGE_QA.md` Q2, Q10 [TARGET] |
| 200 law sections; seal and `/verify` | `legal_corpus.json`; `verify.py` |
| Live site on rules only (`turn_path: rules`) | `app.py` `RULES_ONLY`; `/health` |
| 1,295 tests; the seven anchors | pytest, 12 Dec 2026; `tests/test_50_judge_cases.py` |
| Stage Two and Three; 15 resources from official pages | `README.md`, stages section; `resources_corpus.json` |
| ₹2,000 monthly read as daily; lost last clause | `CHAPTER.md`, "What happened on the ground" |
| PagarBook 10 million+; WorkerSaathi on lablab.ai | `CHAPTER.md`, "Looking honestly at other tools" |
| No trained model, nine languages, Bhashini, WhatsApp last click | `LIMITATIONS.md`; `CHAPTER.md`, "Where the limits sit today" |
