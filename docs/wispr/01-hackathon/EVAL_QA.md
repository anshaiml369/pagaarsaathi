# PagarSaathi: evaluation questions and answers

Say these in your own words. Labels: **[TARGET]** is a plan, not a result; **[FOUNDER]** is your own fact, not in the repo. Every other number is traced in the table at the end. The compound case is **₹5,500**: one week at ₹5,000, plus 7 hours of overtime at ₹500, less a ₹3,000 advance.

## Part 0 · The two openers

**Round 1, before the mentor touches the app.**
Eight contract workers and domestic staff tried this at three sites in December. A short-paid worker says what happened and leaves with the exact sum owed and a sealed record. Would you like to try it yourself?

**Round 2, before the pitch.**
I'm Ansh, nineteen [FOUNDER], and PagarSaathi turns a short-paid worker's own words into an exact, sealed claim. The worker never pays; the union does [TARGET]. I'll show you the record, the market, the edge, and the risks.

## Part 1 · Round 1, the mentor's questions

**1. What does this do that a calculator does not?**
A calculator needs four clean numbers. A worker gives you "kuch chhe din, roz aath sau, teen hazaar advance liya". The app pulls the numbers out of that, asks only for what's missing, reads every number back, and calculates nothing until he says yes. Then it gives him what a calculator can't: a WhatsApp message to the contractor, a complaint draft, the district's labour contacts, and a record sealed with SHA-256 that anyone can check at /verify. The sum is the smallest part of it.

**2. What happens when the model is wrong?**
On the live site there is no model in the loop. It runs the rules path: plain Python. When the model path is on, the model only tags what was said; it never adds, never cites law from memory, never decides the amount. Whatever reads the sentence, the worker hears every number back and has to say yes before any sum. A misread number is caught at the read-back. A worker who says yes to a wrong read-back gets a wrong figure; I say that in LIMITATIONS.md.

**3. How did you test it?**
1,295 automated tests. The rules path finishes 100 of 100 scripted conversations and 1,000 of 1,000 in the larger set. Seven anchor cases must never move, from ₹5,500 to ₹1,900. And I wrote 38 brand-new phrasings before tuning anything on them: the rules finished 19. I publish that number too, because it's the honest one. Then eight real workers, on video.

**4. Who actually used it?**
Eight workers, all real, none of them students: contract workers under contractors and domestic staff. Four at Kabutar Khana, Dadar West, and two at Shivaji Park, Kalyan, on 5 December; two near Universal University, Karjat, on 8 December. Every conversation is on video, with verbal consent. Their words aren't transcribed yet, so I claim no success rate from them. What they did show me was two bugs, both fixed.

**5. Why voice and not a form?**
Because the worker doesn't think in fields. He tells a story: dates, an advance, a Saturday part-payment, in Hindi or Marathi or a mix. A form asks him to do the sorting, and that's the step where he gives up. Voice lets him talk the way he'd talk to a union volunteer. The app does the sorting, asks one thing at a time, and speaks back, so a worker who doesn't read can still check every number.

**6. What is the hash for?**
When the worker confirms, the case is written as canonical JSON and sealed with SHA-256. The short hash goes on the card, in his WhatsApp message and in the complaint draft. Weeks later a labour officer scans the QR or opens /verify, and the server recomputes the hash. Green means the record is exactly what he confirmed. It doesn't prove his numbers are true; it proves nobody changed them afterwards.

**7. What breaks first at scale?**
The deployment, not the logic. Today it's one process, open conversations in memory, cases in one SQLite file. At a lakh users a day, conversations have to move to a shared store like Redis and cases to Postgres; that's not built. After that, cost: with a model on every turn a conversation costs ₹13.08. That's why the rules come first.

**8. What is not built yet?**
No trained model. Routing rules-first with the model only where the rules can't place a sentence, not built. A corroborated attendance record, not built. Nine languages verified, not twenty-two. Nothing is filed for the worker; the complaint is a draft, and the last WhatsApp click is his. And the field videos aren't transcribed into test cases yet; that's the next thing I do.

**9. Why won't someone copy this in a weekend?**
The chat they can copy. What took months is underneath: a rules engine that turns real Hinglish into a confirmed number and finishes 1,000 of 1,000 conversations with no model, divisors it asks instead of assumes, and a law corpus of 200 sections cut from India Code with the repealed acts left out. And every failure is a test now. A weekend copy starts at zero of those.

**10. What would you build next?**
First, the field videos turned into held-out test cases, so the rules learn real speech. Second, the routing: rules first, model only for what they can't place [TARGET]. Third, a corroborated attendance record, so the worker's days aren't only his word [TARGET]. Then one union pilot: twenty workers, four weeks [TARGET].

**When an off-script line fails, say:**
"That's the edge of the rules path: it didn't place that sentence. Let me say it the way a worker usually does, and you'll see the read-back catch it."

## Part 2 · Round 2, the jury's questions

### Problem and market opportunity

**1. What exactly is the problem?**
Wages agreed verbally, advances in cash, part-payments on a Saturday. When a worker is short-paid, there's no written sum, so the contractor's word wins. The labour office and the SAMADHAN portal both start by asking for structured numbers he doesn't have. India Labourline alone handled 3,600+ wage cases, about ₹8 crore, in one year. The law is on his side. His numbers aren't on paper.

**2. How big is the market?**
5.73 crore construction workers alone are registered with state welfare boards, per the Ministry of Labour in January 2025. That's one sector, and only the registered part. The buyer isn't the worker; it's the organisations already sitting with these workers: unions, labour NGOs, helplines. At ₹5 a case [TARGET], a union running a few hundred cases a month is a real, small contract.

**3. Why now?**
The Code on Wages and the OSH Code came into force on 21 November 2025, and the old acts are repealed, so older tools now cite dead law. The OSH Code also makes the principal employer liable when a contractor doesn't pay, at sites with fifty or more contract workers. And speech in Indian languages now works on a cheap phone. Two years ago neither was true.

**4. Why will a worker use it?**
He doesn't download it. A union volunteer or NGO worker who already meets him holds the phone, and he just talks. That's assisted mode. He leaves with something he never had: the exact sum, a message to send, and a record. Eight workers at three sites sat through a full conversation on video. Whether they come back, I don't know yet; that's what the pilot measures [TARGET].

### Competitive edge and adoption potential

**5. Why won't WorkerSaathi or PagarBook build this?**
They could build the chat in a week. The moat isn't the chat. It's the corpus: 200 sections cut from India Code, repealed acts left out. And it's the deterministic guarantee: a rules engine where Python does every rupee and finishes 1,000 of 1,000 conversations with no model. PagarBook is the employer's ledger, with ten million plus downloads; it can't become the worker's evidence against that employer. WorkerSaathi navigates legal aid; we build the record a petition needs.

**6. Who is your first paying customer, and what have they signed?**
Nobody has signed anything. A union pilot is proposed, not signed: twenty workers, four weeks [TARGET]. I'm not going to name a partner I don't have. What I have is the product running live, eight field conversations on video, and a pitch to one union: we turn your volunteers' phone-call arithmetic into a sealed case in minutes.

**7. How does it spread?**
Through organisations, not app stores. One union volunteer can run many cases [TARGET]. Every case leaves a /verify link and a QR on the record, so the labour officer or CA who receives it sees the product working. The worker's WhatsApp message carries the hash to the contractor. Each case is an advert to the people who decide.

**8. How do you use Wispr Flow?**
Two ways, exactly. I built the product with Wispr Flow, and in the demo it's the input path: Flow on the device types into our board, and the app receives text. A worker's own phone usually doesn't have Flow, so the product's runtime speech-to-text for the microphone button is Sarvam. I didn't use a Wispr API; it wasn't required, and the Wispr team confirmed that by email [FOUNDER].

### Technical depth and relevance

**9. What does it cost you, and what do you charge?**
On the rules path no model runs, so the cost is voice: about ₹1.80 a conversation. The union pays ₹5 a case [TARGET], which leaves about ₹3.20 before hosting [TARGET]. With a model on every turn, one full conversation measured ₹13.08. That's what the routing fix addresses: rules first, model only where the rules can't place a sentence. That routing is not built yet.

**10. Where is the AI, and where isn't it?**
The model can tag what a worker said; that's its whole job, and today it's switched off on the live site. It never does arithmetic, never cites law from memory, never decides the amount. Python does every rupee, from real calendar dates when he gives them. The law is retrieved from the corpus, not generated. Each case is sealed with SHA-256 and /verify recomputes it.

**11. How do you know the numbers are right?**
1,295 automated tests. The rules path passes 100 of 100 and 1,000 of 1,000. Seven anchors can never move: ₹5,500, ₹18,000, ₹5,000, ₹700, ₹2,100, ₹5,294, ₹1,900. And the worker confirms every number before any sum. Where I'm weak, I publish it: on 38 new phrasings the rules finished 19 the first time.

**12. What did the field test change?**
Two real failures, both fixed. A ₹2,000 monthly wage was read as daily, giving ₹24,000 instead of ₹1,200. And long sentences lost their last clause, the "nothing paid" part. Now monthly rates are never converted silently, and the app asks how many days he actually worked in the range. That's the value of eight real conversations: they broke things the tests didn't.

### Risks and challenges

**13. What's the biggest risk?**
Real speech. Workers don't give four tidy numbers, and the rules finished only half of new phrasings first time. The read-back stops a wrong number becoming a wrong sum, but an unfinished conversation is a worker lost. The fix is the field videos turned into test cases, then the pilot [TARGET].

**14. What if the model or the voice service fails?**
The live site already runs with no model, so that failure is already priced in. If Sarvam fails, recorded clips or the browser's voice speak instead, one voice at a time. If there's no voice for that language, the line stays on screen. The arithmetic never depends on a service staying up.

**15. What about privacy and data?**
No accounts, no analytics. Cases sit in one SQLite file on the server, and a recording isn't kept, only its fingerprint. The weakness is that there's no backup yet, and the hash isn't anchored outside our server, so someone who controls the server could change both. I say that in LIMITATIONS.md. The worker keeping his short hash is what makes a change visible.

**16. What can't you do?**
Enforce. The message is a request, and the complaint is a draft the worker files. The hash shows a record changed, not that its facts are true. There's no trained model, and nine languages are verified, not twenty-two.

## Part 3 · The three honesty answers, both rounds

**1. How do you know the worker isn't lying?**
Today, nothing stops it. It's a self-reported record: what he said, what he confirmed, sealed so it can't be changed afterwards. When a dispute is raised, it's corroborated the normal way, by the union or by the contractor's own books. And under Section 59 of the Code on Wages, once a claim is filed, the burden of proof is on the employer to show the wages were paid. A corroborated attendance log is the next build; it is not built [TARGET].

**2. What is not built?**
There's no trained model. The model-based chat can loop on off-script input, so it's behind a flag, and the live site runs the rules path only. Nine languages are verified, not twenty-two. The last WhatsApp click is the worker's, because WhatsApp has no consumer API. And nothing is filed for him: the complaint is a draft.

**3. What happens if the contractor refuses?**
That's Stage Two, and the worker chooses it. The app gives him the labour office for his district, India Labourline on 1800-833-9020, one NGO, and a formal complaint, and puts a follow-up date in his phone's calendar. If that fails too, Stage Three is a court-ready draft for review. Every contact comes from an official page.

## Where each number comes from

| Fact | Source |
|---|---|
| 8 workers, sites, dates, video, consent, not transcribed | `docs/FIELD_TEST_LOG.md` |
| 1,295 tests; 100/100; 1,000/1,000; seven anchors | pytest 12 Dec 2026; `test_runner_100.py`; `eval_runner.py`; `tests/test_50_judge_cases.py` |
| 19 of 38 new phrasings | `SCALING.md` §3; `CHAPTER.md` |
| ₹1.80 voice; ₹13.08 per model conversation; routing NOT BUILT; Redis/Postgres NOT BUILT | `SCALING.md` §1, §2, §4; `PITCH_DECK.md` slide 10 |
| ₹5 a case, ₹3.20 margin, 20-worker 4-week pilot | `docs/JUDGE_QA.md` [TARGET] |
| 200 law sections; SHA-256 seal; /verify and QR | `legal_corpus.json`; `audit.py`; `verify.py` |
| Live site rules only | `app.py` `RULES_ONLY`; `/health` `turn_path: rules` |
| 3,600+ cases, about ₹8 crore | `PITCH_DECK.md` slide 3 |
| 5.73 crore BoCW workers | PIB, January 2025: https://pib.gov.in/PressReleasePage.aspx?PRID=2092732 |
| Codes in force 21 Nov 2025; OSH Code principal-employer liability; Code on Wages s.59 | `docs/JUDGE_QA.md`; `CHAPTER.md` |
| ₹2,000 monthly read as daily; lost last clause | `CHAPTER.md` |
| PagarBook 10 million+; WorkerSaathi | `CHAPTER.md` |
| Wispr Flow input path; Sarvam runtime STT; no Wispr API | `README.md`; Wispr email [FOUNDER] |
| No backup; hash not anchored; no trained model; nine languages; WhatsApp click | `LIMITATIONS.md` |
| Stages Two and Three; India Labourline 1800-833-9020 | `README.md`; `resources_corpus.json` |
| Age nineteen | [FOUNDER] |
