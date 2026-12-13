# Round 1 sheet: the mentor at the table

Read once, say it your own way. **[TARGET]** is a plan, not a result. **[FOUNDER]** is your own fact. Every other number is traced at the end.

## Opener

Eight contract workers and domestic staff used this at three sites in December. A short-paid worker talks, and leaves with the exact sum owed and a sealed record. Would you like to try it yourself?

## The ten questions

**1. What does this do that a calculator does not?**
A calculator needs four clean numbers. A worker says "kuch chhe din, roz aath sau, teen hazaar advance liya." The app pulls the numbers out of that, asks only for what is missing, reads every number back, and calculates nothing until he says yes. Then it gives him what a calculator can't: a message for the contractor, a complaint draft, his district's labour contacts, and a sealed record anyone can check.

**2. What happens when the model is wrong?**
On the live site no model runs at all; it is the rules path, plain Python. When the model is switched on, it only tags what was said. It never adds, never cites law, never decides the amount. Either way the worker hears every number back and must say yes before any sum, so a misread number is caught there. If he says yes to a wrong read-back, he gets a wrong figure, and I say so in the limitations page.

**3. How did you test it?**
1,329 automated tests. The rules path finishes 100 of 100 scripted conversations and 1,000 of 1,000 in the larger set, and seven anchor cases, from ₹5,500 down to ₹1,900, must never move. I also wrote 38 new phrasings before tuning on them, and the rules finished 19. I publish that number because it is the honest one. Then eight real workers, on video.

**4. Who actually used it?**
Eight real workers, no students: contract workers and domestic staff. Four at Kabutar Khana in Dadar West and two at Shivaji Park in Kalyan on 5 December, two near Universal University in Karjat on 8 December. Every conversation is on video with verbal consent. Their words are not transcribed yet, so I claim no success rate from them and I have no verbatim quote to give you. They did surface two bugs, both fixed.

**5. Why voice and not a form?**
Because a worker doesn't think in fields. He tells a story: dates, an advance, a part-payment on a Saturday, in Hindi or Marathi or a mix. A form makes him do the sorting, and that is where he gives up. Voice lets him talk the way he would to a union volunteer. The app sorts, asks one thing at a time, and speaks back, so a worker who doesn't read can still check every number.

**6. What is the hash for?**
When he confirms, the case is written out and sealed with SHA-256. The short hash goes on his card, in his WhatsApp message and in the complaint draft. Weeks later a labour officer scans the QR and the server recomputes it. Green means the record is exactly what he confirmed. It doesn't prove his numbers are true; it proves nobody changed them afterwards.

**7. What breaks first at scale?**
The deployment, not the logic. Today it is one process, conversations in memory, cases in one SQLite file. At a lakh users a day, conversations must move to a shared store and cases to a server database; that is not built. After that it's cost: with a model on every turn one conversation measured ₹13.08, which is why the rules come first.

**8. What is not built yet?**
No trained model. Routing rules-first, with the model only where the rules can't place a sentence, is not built. A corroborated attendance log is not built. Nine languages are verified, not twenty-two. Nothing is filed for the worker; the complaint is a draft and the last WhatsApp click is his. And the field videos are not yet turned into test cases.

**9. Why won't someone copy this in a weekend?**
The chat they can copy. What took months is underneath: a rules engine that turns real Hinglish into a confirmed number and finishes 1,000 of 1,000 conversations with no model, divisors it asks for instead of assuming, and 200 law sections cut from India Code with only the laws in force ever cited. And every failure I've found is now a test. A weekend copy starts at zero of those.

**10. What would you build next?**
First, the field videos turned into held-out test cases, so the rules learn real speech. Second, the routing: rules first, model only for what they can't place [TARGET]. Third, a corroborated attendance log, so his days aren't only his word [TARGET]. Then one union pilot, twenty workers for four weeks [TARGET].

**When an off-script line fails, say:**
That's the edge of the rules path; it didn't place that sentence. Let me say it the way a worker usually does, and watch the read-back catch it.

## The three honesty answers

**How do you know the worker isn't lying?**
Today nothing stops it. It is a self-reported record: what he said and confirmed, sealed so it can't change afterwards. When a dispute is raised it is corroborated the normal way, by the union or the contractor's own books, and under Section 59 of the Code on Wages, once a claim is filed, the employer carries the burden of proving the wages were paid. A corroborated attendance log is the next build, and it is not built [TARGET].

**What is not built?**
No trained model. The model-based chat can loop on off-script input, so it sits behind a flag and the live site runs the rules path only. Nine languages are verified, not twenty-two. The last WhatsApp click is the worker's, and nothing is filed for him.

**What happens if the contractor refuses?**
That's Stage Two, and the worker chooses it. The app gives him the labour office for his district, India Labourline on 1800-833-9020, one NGO, a formal complaint draft, and a follow-up date in his phone's calendar.

## How it works, in one breath

The worker speaks in his own language. Wispr Flow on the device, or the phone's microphone, turns it into text; the app receives text, never audio. A language model can tag what he said: the days, the rate and its unit, the advance, the payments, any dates. It never calculates. Python takes those tags. Given dates, it counts the exact working days between them; given a month, that month's weekdays; then it works out what is owed. He hears every number read back, and only when he says haan is the case sealed with a SHA-256 hash over the confirmed facts. The law is never written by a model: two hundred sections from India Code are indexed on our server, and the section is retrieved with its official link. And the rules path does all of this with no model and no key, finishing 100 of 100 test conversations.

## Where each number comes from

| Fact | Source |
|---|---|
| Eight workers, three sites, dates, video, consent, not transcribed, no quote | docs/FIELD_TEST_LOG.md |
| 1,329 tests; 100/100; 1,000/1,000; seven anchors | pytest, test_runner_100.py, eval_runner.py, 13 Dec 2026 |
| 19 of 38 new phrasings | SCALING.md §3 |
| ₹13.08 a model conversation; shared store and routing not built | PITCH_DECK.md; SCALING.md §2, §4 |
| 200 sections, only in-force laws cited; SHA-256; QR and /verify | legal_corpus.json; rag.py; audit.py; verify.py |
| Live site rules only | /health: turn_path rules |
| Section 59, burden on employer | docs/JUDGE_QA.md |
| Nine languages; WhatsApp click; no trained model; read-back limit | LIMITATIONS.md |
| Stage Two, India Labourline 1800-833-9020 | README.md; resources_corpus.json |
| Pilot of twenty workers, four weeks | docs/JUDGE_QA.md [TARGET] |
