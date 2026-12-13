# Round 1: the mentor's table

## Opener

Eight contract workers and domestic staff used this in December. A short-paid worker talks, and leaves with the exact sum owed and a sealed record. Will you try it as a worker?

## Build depth (50%)

**What did you build beyond the APIs?**
The rules path: plain Python that reads Hinglish, asks one missing number at a time, and finishes 100 of 100 conversations with no model. A calendar that counts real working days. 200 law sections cut from India Code. Fifteen checked labour contacts. A SHA-256 seal with a verify page. A three-stage escalation ladder. And 1,330 tests.

**What is deterministic and what is not?**
Only reading is not. A model can tag what the worker said: days, rate, advance, payments, dates. Everything after that is Python: the arithmetic, the calendar count, which law section is cited, the hash. The rules path runs that same arithmetic with no model and no key, and that is what runs live today.

**What happens when the model misreads a fact?**
Python won't calculate until every fact is filled. The worker hears every number read back and has to say haan before any sum. Nothing is sealed without that yes. If the model fails outright, the rules path still produces the number. A worker who says yes to a wrong read-back still gets a wrong figure.

## Live reliability (20%)

**What happens if I type something you didn't script?**
The rules path answers it or asks plainly for what it needs; a "Hello" gets an offer to talk about pay, not a wage question. If it can't place a sentence, it asks again in other words. The model-based chat can loop on off-script lines, so it sits behind a flag and isn't live.

**What happens if the network drops?**
The phone still has to reach our server. Past that, the rules path needs no outside call and no key: the arithmetic, the calendar and the law citation all run on our server. Only the voice needs Sarvam, and without it the line stays on screen and the browser's own voice can speak.

**Show me a failure and how it looks to the worker.**
If his voice isn't heard, he gets a soft cream card in his own language: "I did not hear that. Please say it again, I am listening." It never says server, connection or error. A test checks for those words in all nine languages. The mic is ready again at once.

## Voice-first flow (15%)

**How much of the task runs on voice?**
All of it. He speaks the problem, answers each question by voice, hears every reply spoken back in his language, and confirms with "haan". The input is Wispr Flow on the device, or the phone mic for a phone without it. The only tap he has to make is the last WhatsApp send.

**Why voice and not a form?**
Many of these workers don't read forms, and none of them think in fields. He tells a story: dates, an advance, a Saturday part-payment, in Hindi, Marathi or a mix. At the site he already says all of this out loud. The voice is the interface, and the app does the sorting.

**What is the worker's first screen?**
Four big language buttons in their own scripts, Hindi, English, Marathi and Gujarati, and five more below. After his tap, a twelve-second guide plays in that language and stops on a real QR until he taps Start. Then the voice board.

## User fit for voice (15%)

**Who is the user, and what is the pain?**
Contract workers and domestic staff, paid by word of mouth, in cash, with advances in between. When they're short-paid there's no record and no proof, and they don't know where to go. The contractor's number wins because it is the only number.

**Who actually used it?**
Eight real workers, no students: four in Dadar West and two in Kalyan on 5 December, two near Karjat on 8 December. All on video with verbal consent. Names and amounts were not recorded; the log is an index to the videos, so I claim no success rate from them.

**What did real use change that you didn't have?**
I have no verbatim request on record, so this is what their speech broke. Real Hinglish read ₹2,000 a month as a day rate, giving ₹24,000 instead of ₹1,200. Now monthly rates are never converted silently, and the app asks how many days he actually worked.

## The numbers, and where each comes from

**5.73 crore**: construction workers registered with state BoCW welfare boards. [SOURCED: PIB, Ministry of Labour & Employment, January 2025]

**8 testers, 3 sites**: contract workers and domestic staff at Kabutar Khana Dadar West, Shivaji Park Kalyan, and near Universal University Karjat, 5 and 8 December 2026, on video with consent. [FIELD TEST]

**1,330 tests**: pytest, all passing; 100 of 100 on the scripted corpus and 1,000 of 1,000 on the generated corpus. [REPO]

**20,000 consented rows**: the training set the plan prices, double-annotated, with a held-out test written by a different person; about ₹1.3–3.8 lakh to annotate. [TARGET: docs/TRAINING_PLAN.md]

**No neural model trained yet**: the plan is in the repo and no fine-tuning has run; the only model trained is a small classifier on synthetic sentences, which scored 0.378 on its own test. [REPO]

**20 workers, 4 weeks**: the pilot proposed with one union or legal-aid helpline, judged on four metrics: amounts matching a hand calculation, cases ending in a sent message or draft, rupees recovered, and cost per case against ₹5. [TARGET]

Training needs tens of thousands of consented worker sentences in nine languages, labelled twice, with a test set written by someone else. Annotating 20,000 rows costs about ₹1.3–3.8 lakh; the plan doesn't yet say how many weeks collection takes. Once the data exists, a training run is a few GPU-hours on a rented machine. Evaluation needs that held-out set and a four-week pilot with one union. No neural model has been trained yet, and a score without a held-out set means nothing.
