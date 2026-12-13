# Round 2: the jury

## Opener

I'm Ansh, nineteen [FOUNDER]. PagarSaathi turns a short-paid worker's words into an exact, sealed claim, and the worker never pays. I'll show you the record, the market, the edge, and the risks.

## Problem and market opportunity (25%)

**Who is the user, and how many are there?**
Construction and daily-wage workers paid in cash on a verbal rate. When they're short-paid there's no written sum. To size it with one hard number: 5.73 crore construction workers are registered with state welfare boards, per the Ministry of Labour in January 2025. That's registered construction workers only, not every daily-wage worker. India Labourline alone handled 3,600+ wage cases in a year.

**Who pays, and how much?**
Never the worker. A union or labour NGO pays about ₹5 a case [TARGET]. A chartered accountant checking wage records pays for a verification seat [TARGET]. An ethical contractor pays for compliance protection, because the OSH Code makes the principal employer liable [TARGET]. None of this is agreed with anyone yet; the twenty-worker union pilot sets the price [TARGET].

**Why now?**
The Code on Wages and the OSH Code came into force on 21 November 2025, so older tools cite repealed law. The OSH Code makes the principal employer liable when a contractor doesn't pay. Crores of construction workers are already registered with welfare boards. And a cheap smartphone in the worker's hand now understands Hindi and Marathi speech.

## Competitive edge and adoption potential (25%)

**Who else does this?**
PagarBook, ten million plus downloads, is the employer's attendance and salary ledger. WorkerSaathi is a voice-first legal-aid navigator from a hackathon; I haven't run it. HakDaar I saw named in the cohort, with no product page to inspect. Awaaz I haven't verified. What they leave is the step before legal help: a confirmed rupee figure from messy memory.

**Why won't WorkerSaathi or PagarBook build this?**
The chat isn't the moat; copying it is a weekend. The moat is the corpus, 200 sections cut from India Code with only laws in force cited, and the guarantee: Python does every rupee and the rules finish 1,000 of 1,000 conversations with no model. That's months of work. PagarBook also can't become evidence against its own paying customer.

**How do the first thousand workers arrive?**
Through a union or a legal-aid helpline, not the contractor and not an ad. A volunteer who already meets workers holds the phone and the worker just talks. The first step is one pilot, twenty workers for four weeks [TARGET]. Every case leaves a QR, so the officer or CA who receives it sees it work.

## Technical depth and relevance (25%)

**How is the arithmetic guaranteed?**
Python does every rupee; no model ever calculates. Days come from a real calendar count when he gives dates or a month, and he confirms every number before any sum. The rules path finishes 100 of 100 and 1,000 of 1,000 conversations with no model and no key, and seven anchor cases may never move.

**How is the law cited?**
It's retrieved, never generated. 200 sections are cut from India Code and indexed on our own server, and a question is matched in memory with no network call. Only the Code on Wages and the OSH Code, the laws in force, are cited, and each citation carries its official India Code link.

**How do you use Wispr Flow?**
Two ways. I built the product with Wispr Flow, and in the demo it's the input path: Flow on the device types into our board and the app receives text. A Dadar worker doesn't have Flow on his phone, so the runtime speech-to-text is Sarvam. A Wispr API wasn't required; the Wispr team confirmed that by email [FOUNDER].

## Risks and challenges (25%)

**How do you know the worker isn't lying?**
Today, nothing stops it. It's a self-reported record, sealed so it can't change afterwards. In a dispute it's corroborated by the union or the contractor's own books, and under Section 59 of the Code on Wages, once a claim is filed, the employer must prove the wages were paid. A corroborated attendance log is next, and not built [TARGET].

**What is not built?**
No trained model. The model-based chat can loop on off-script input, so it's behind a flag and the live site runs the rules path only. Nine languages are verified, not twenty-two. Nothing is filed for the worker; the complaint is a draft, and the last WhatsApp click is his.

**What breaks at scale?**
The deployment first: one process and one SQLite file; a shared store isn't built. Then model cost: one conversation with a model on every turn measured ₹13.08. The rules path is the scale story, at about ₹1.80 of voice. Routing rules first, model only where the rules can't place a sentence, fixes the cost, and it isn't built.

## The numbers, and where each comes from

**5.73 crore**: construction workers registered with state BoCW welfare boards. [SOURCED: PIB, Ministry of Labour & Employment, January 2025]

**8 testers, 3 sites**: contract workers and domestic staff at Kabutar Khana Dadar West, Shivaji Park Kalyan, and near Universal University Karjat, 5 and 8 December 2026, on video with consent. [FIELD TEST]

**1,330 tests**: pytest, all passing; 100 of 100 on the scripted corpus and 1,000 of 1,000 on the generated corpus. [REPO]

**20,000 consented rows**: the training set the plan prices, double-annotated, with a held-out test written by a different person; about ₹1.3–3.8 lakh to annotate. [TARGET: docs/TRAINING_PLAN.md]

**No neural model trained yet**: the plan is in the repo and no fine-tuning has run; the only model trained is a small classifier on synthetic sentences, which scored 0.378 on its own test. [REPO]

**20 workers, 4 weeks**: the pilot proposed with one union or legal-aid helpline, judged on four metrics: amounts matching a hand calculation, cases ending in a sent message or draft, rupees recovered, and cost per case against ₹5. [TARGET]

Training needs tens of thousands of consented worker sentences in nine languages, labelled twice, with a test set written by someone else. Annotating 20,000 rows costs about ₹1.3–3.8 lakh; the plan doesn't yet say how many weeks collection takes. Once the data exists, a training run is a few GPU-hours on a rented machine. Evaluation needs that held-out set and a four-week pilot with one union. No neural model has been trained yet, and a score without a held-out set means nothing.
