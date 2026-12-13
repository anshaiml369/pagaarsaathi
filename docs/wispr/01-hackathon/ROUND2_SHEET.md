# Round 2 sheet: the jury

Read once, say it your own way. **[TARGET]** is a plan, not a result. **[FOUNDER]** is your own fact. Every other number is traced at the end.

## Opener

I'm Ansh, nineteen [FOUNDER]. PagarSaathi turns a short-paid worker's words into an exact, sealed claim; eight real workers used it in December. The worker never pays. I'll show you the record, the market, the edge, and the risks.

## Problem and market

**1. Who is the user?**
A contract worker or domestic worker paid in cash on a verbal rate: a week here, an advance there, a part-payment on Saturday. When he's short-paid there's no written sum, so the contractor's word wins. The labour office and the grievance portals start by asking for structured numbers he doesn't have. Eight such workers, at three sites in Mumbai, Kalyan and Karjat, used the app in December.

**2. How many of them are there?**
5.73 crore construction workers alone are registered with state welfare boards, per the Ministry of Labour in January 2025. That is one sector, and only the registered part. India Labourline by itself handled more than 3,600 wage cases, about ₹8 crore, in one year. The need is not in doubt; the missing piece is the number on paper.

**3. Who pays, and how much?**
Never the worker. The buyer is whoever already sits with him: a union, a labour NGO, a helpline. The model I'd test is about ₹5 a case [TARGET], not agreed with anyone yet. A union running a few hundred cases a month makes that a small, real contract [TARGET].

**4. Why now?**
The Code on Wages and the OSH Code came into force on 21 November 2025 and the old acts are repealed, so older tools now cite dead law. The OSH Code also makes the principal employer liable when a contractor doesn't pay, at sites with fifty or more contract workers. And speech in Indian languages now works on a cheap phone. Two years ago neither was true.

## Competitive edge and adoption

**5. Who else does this?**
Nobody does this exact job. PagarBook is the employer's attendance ledger, with more than ten million downloads. WorkerSaathi helps workers navigate legal aid. The labour office's own portals take a complaint once you already have the numbers. We build the number and the sealed record that every one of those needs as input.

**6. Why won't WorkerSaathi or PagarBook build it?**
PagarBook is sold to the employer; it can't become the worker's evidence against that employer without losing its customer. WorkerSaathi could build the chat in a week, but the chat isn't the hard part. The hard part is the rules engine and the law corpus underneath, and that's months, not a sprint.

**7. What is the moat?**
Three things. A rules engine where Python does every rupee and finishes 1,000 of 1,000 conversations with no model. A corpus of 200 sections cut from India Code, with only the laws in force ever cited. And every real failure becomes a permanent test, so the gap widens with each field visit. None of that is a trained model, and I don't claim one.

**8. How do the first thousand workers arrive?**
Through organisations, not app stores. A union volunteer holds the phone and the worker just talks; one volunteer can run many cases [TARGET]. Every case leaves a QR and a verify link, so the labour officer or CA who receives it sees the product working. The first step is one union pilot, twenty workers for four weeks [TARGET]. Nothing is signed yet.

## Technical depth

**9. How is the arithmetic guaranteed?**
Python does every rupee; no model ever calculates. Days come from real calendar dates when the worker gives them. The worker hears every number read back and must say yes first. 1,329 automated tests, 100 of 100 and 1,000 of 1,000 conversations, and seven anchor cases that may never move, ₹5,500, ₹18,000, ₹5,000, ₹700, ₹2,100, ₹5,294 and ₹1,900.

**10. How is the law cited?**
It is retrieved, never generated. 200 sections are cut from India Code and indexed on our own server; a question is matched in memory with no network call. Only the Code on Wages and the OSH Code, the laws in force, are cited, and each citation carries its official India Code link.

**11. What does the model do?**
One job: tag what the worker said, the days, the rate and its unit, the advance, the payments, the dates. It never does arithmetic, never cites law, never decides the amount. On the live site today it is switched off, because the model-based chat can loop on off-script input.

**12. What does the rules path do?**
Everything, with no model and no key. It reads Hindi, Hinglish, Marathi, Gujarati and English, asks one missing number at a time, counts dates on the calendar, reads back, computes, seals, and drafts the message and the complaint. It is what runs live, and it costs only the voice.

## Risks

**13. What stops the worker lying?**
Today, nothing. It is a self-reported record, sealed so it can't change afterwards. It is corroborated the normal way when a dispute is raised, by the union or the contractor's books. Under Section 59 of the Code on Wages, once a claim is filed the employer must prove the wages were paid. A corroborated attendance log is next, and not built [TARGET].

**14. What is not built?**
No trained model. Rules-first routing is not built. The model chat loops, so it's behind a flag. Nine languages are verified, not twenty-two. Nothing is filed for the worker, and the last WhatsApp click is his. The field videos are not yet transcribed into tests.

**15. What breaks at scale?**
The deployment first: one process, conversations in memory, one SQLite file. A shared store and a server database are needed and not built. Then real speech: on 38 new phrasings the rules finished 19 the first time. The read-back stops a wrong sum, but an unfinished conversation is a worker lost.

**16. What happens if the contractor refuses?**
Stage Two, which the worker chooses: the labour office for his district, India Labourline on 1800-833-9020, one NGO, a formal complaint draft, and a follow-up date in his phone's calendar. The app can't enforce anything; it makes the claim exact and hard to deny.

## The two exact answers

**What does it cost you, and what do you charge?**
On the rules path no model runs, so the cost is voice, about ₹1.80 a conversation. The union pays about ₹5 a case [TARGET], which leaves about ₹3.20 before hosting [TARGET]. With a model on every turn, one full conversation measured ₹13.08. Routing rules first, with the model only where the rules can't place a sentence, is what fixes that, and it is not built yet.

**How do you use Wispr Flow?**
Two ways. I built the product with Wispr Flow, and in the demo it's the input path: Flow on the device types into our board and the app receives text. A worker in Dadar doesn't have Wispr Flow on his phone, so the product's runtime speech-to-text for the microphone button is Sarvam. I didn't use a Wispr API; it wasn't required, and the Wispr team confirmed that by email [FOUNDER].

## The three honesty answers

**How do you know the worker isn't lying?**
Today nothing stops a self-reported record. It is corroborated by the union or the contractor's books when a dispute is raised, and under Section 59 the burden of proof moves to the employer once a claim is filed. A corroborated attendance log is the next build, not built [TARGET].

**What is not built?**
No trained model. The model chat loops, so it's behind a flag. Nine languages verified, not twenty-two. The WhatsApp last click is the worker's.

**What happens if the contractor refuses?**
Stage Two: the district labour office, India Labourline, one NGO, a formal complaint, and a follow-up date in the calendar.

## Where each number comes from

| Fact | Source |
|---|---|
| Eight workers, three sites, December | docs/FIELD_TEST_LOG.md |
| 5.73 crore registered construction workers | PIB, January 2025, PRID 2092732 |
| 3,600+ cases, about ₹8 crore | PITCH_DECK.md slide 3 |
| ₹5 a case, ₹3.20, twenty-worker pilot | docs/JUDGE_QA.md [TARGET] |
| ₹1.80 voice; ₹13.08 model conversation; routing and shared store not built; 19 of 38 | SCALING.md; PITCH_DECK.md |
| Codes in force 21 Nov 2025; principal-employer liability; Section 59 | docs/JUDGE_QA.md; CHAPTER.md |
| PagarBook 10 million+; WorkerSaathi | CHAPTER.md |
| 1,329 tests; 100/100; 1,000/1,000; seven anchors | pytest and runners, 13 Dec 2026 |
| 200 sections, in-force laws cited, India Code links | legal_corpus.json; rag.py |
| Model off live; loops behind a flag | /health turn_path rules; LIMITATIONS.md |
| Wispr Flow input path; Sarvam runtime STT; no API | README.md; Wispr email [FOUNDER] |
| Stage Two; India Labourline 1800-833-9020 | README.md; resources_corpus.json |
| Age nineteen | [FOUNDER] |
