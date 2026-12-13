# Round 1: the one-minute sheet

## Opener

Eight contract workers and domestic staff used this at three sites in December. A short-paid worker talks, and leaves with the exact sum owed. Would you like to try it?

## The five questions

**1. What does this do that a calculator does not?**
A calculator needs four clean numbers. A worker says "kuch chhe din, roz aath sau, teen hazaar advance." The app pulls the numbers out, asks only what's missing, reads them back, and calculates after he says yes. Then it gives him a message, a complaint draft, labour contacts, and a sealed record.

**2. What happens when the model is wrong?**
On the live site no model runs; it's plain Python. When a model is on, it only tags what was said, never the sum. Either way the worker hears every number back and must say yes, so a misread number is caught there.

**3. Who used it?**
Eight real workers, no students: four in Dadar West and two in Kalyan on 5 December, two near Karjat on 8 December. All on video, with consent. Their words aren't transcribed yet, so I claim no success rate. They found two bugs, both fixed.

**4. What is the hash for?**
When he confirms, the case is sealed with SHA-256. The short hash goes on his card and his message. A labour officer scans the QR and the server recomputes it. Green means nobody changed it afterwards. It doesn't prove his numbers are true.

**5. What is not built yet?**
No trained model. Rules-first routing isn't built, and neither is a corroborated attendance log. Nine languages are verified, not twenty-two. Nothing is filed for him; the complaint is a draft and the last WhatsApp click is his.

## The technical-depth line

Python does every rupee, from real calendar dates, and the worker confirms each number first. The law is retrieved from India Code, never generated. With no model and no key, the rules path still finishes 100 of 100 conversations.
