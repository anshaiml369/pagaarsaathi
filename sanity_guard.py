"""Three guards on the rules path, around the turn and never inside the arithmetic (wage_math is untouched).

1. A number no wage can have is refused, and the state does not move: more than 366 days, more than ₹10,000 a
   day, or more than ₹10,00,000 of advance or payments. Said again, the app says it cannot work with it.
2. Advance or payments more than three times what was earned: one warning before the read-back. Yes shows the
   read-back as before; no opens the edit panel, and nothing is calculated.
3. A line with "overtime" that the rules cannot read is named once ("how many hours, at how much an hour?"),
   never silently dropped or read as another number."""
import re

LANGS = ("hi", "en-mix", "mr", "gu")
NUM = r"(\d{1,3}(?:,\d{2,3})+|\d+)"
DAYS_AFTER = re.compile(NUM + r"\s*(?:din|dino|dinon|days?|दिन|दिवस|દિવસ)\b", re.I)
RATE_BEFORE = re.compile(r"(?:\broz\b|\brozana\b|\bdaily\b|रोज़|रोज|રોજ)\s*(?:ke|ka|ki)?\s*(?:rs\.?|₹)?\s*" + NUM, re.I)
RATE_AFTER = re.compile(NUM + r"\s*(?:rs\.?|rupees?|rupaye|rupaiye|₹|रुपये|रुपए)?\s*(?:a day|per day|daily|roz|"
                        r"din ka|रोज़|रोज|प्रतिदिन|રોજ)", re.I)
ANY = re.compile(NUM)
BARE = re.compile(r"^\s*(?:rs\.?|₹)?\s*" + NUM + r"\s*(?:rs\.?|rupees?|rupaye|₹|din|days?|दिन)?\s*\.?\s*$", re.I)
# a number said in the overtime line ("do janm", "3 ghante"): without one, the rules' own overtime follow-up asks
HAS_NUMBER = re.compile(r"\d|\b(ek|do|teen|char|chaar|paanch|panch|chhe|chhah|saat|aath|nau|das|one|two|three|four|"
                        r"five|six|seven|eight|nine|ten)\b|एक|दो|तीन|चार|पांच|पाँच|छह|सात|आठ|नौ|दस", re.I)
OT_WORD = re.compile(r"over\s*-?\s*time|ओवरटाइम|ओव्हरटाइम|ઓવરટાઇમ", re.I)
YES = re.compile(r"^\W*(yes|haan|haa|han|ha|hanji|haanji|ji haan|sahi|correct|ok|हाँ|हां|हा|हो|होय|જી|હા|હાં)\b", re.I)
NO = re.compile(r"^\W*(no|nahi|nahin|nai|na|galat|wrong|नहीं|नही|ना|नको|ના|નથી|ખોટું)\b", re.I)

TOO_BIG = {"hi": "यह रकम बहुत बड़ी लग रही है। क्या आप दोबारा बता सकते हैं?",
           "en-mix": "That number seems too large. Can you say it again?",
           "mr": "ही रक्कम खूप मोठी वाटते. तुम्ही पुन्हा सांगू शकता का?",
           "gu": "આ રકમ બહુ મોટી લાગે છે. શું તમે ફરી કહી શકો?"}
CANNOT = {"hi": "मैं इस रकम के साथ हिसाब नहीं कर सकता। कृपया सही रकम बताइए।",
          "en-mix": "I can't work out the account with that number. Please tell me the correct amount.",
          "mr": "या रकमेसोबत मी हिशोब करू शकत नाही. कृपया योग्य रक्कम सांगा.",
          "gu": "આ રકમ સાથે હું હિસાબ કરી શકતો નથી. કૃપા કરીને સાચી રકમ કહો."}
EXCESS = {"hi": "आपका {what} {big} आपकी कमाई {earned} से बहुत ज़्यादा है। क्या यह सही है?",
          "en-mix": "Your {what} of {big} is far more than your earnings of {earned}. Is that right?",
          "mr": "तुमचा {what} {big} तुमच्या कमाईपेक्षा ({earned}) खूप जास्त आहे. हे बरोबर आहे का?",
          "gu": "તમારો {what} {big} તમારી કમાણી {earned} કરતાં ઘણો વધારે છે. શું આ સાચું છે?"}
WHAT = {"advance": {"hi": "एडवांस", "en-mix": "advance", "mr": "ॲडव्हान्स", "gu": "એડવાન્સ"},
        "both": {"hi": "एडवांस और मिला पैसा", "en-mix": "advance and money received", "mr": "ॲडव्हान्स आणि मिळालेले पैसे",
                 "gu": "એડવાન્સ અને મળેલા પૈસા"}}
OT_ASK = {"hi": "आपने ओवरटाइम का ज़िक्र किया। कितने घंटे, और कितने रुपये घंटे के?",
          "en-mix": "You mentioned overtime. How many hours, and how many rupees an hour?",
          "mr": "तुम्ही ओव्हरटाइमचा उल्लेख केला. किती तास, आणि तासाला किती रुपये?",
          "gu": "તમે ઓવરટાઇમની વાત કરી. કેટલા કલાક, અને કલાકના કેટલા રૂપિયા?"}


def _n(s):
    return int(s.replace(",", ""))


def _too_big(session, text):
    """The out-of-range number in this line, or None."""
    import conversation
    state = session["state"]
    for m in DAYS_AFTER.finditer(text):
        if _n(m.group(1)) > 366:
            return _n(m.group(1))
    for rx in (RATE_BEFORE, RATE_AFTER):
        for m in rx.finditer(text):
            if _n(m.group(1)) > 10000:
                return _n(m.group(1))
    for m in ANY.finditer(text):
        if _n(m.group(1)) > 1000000:
            return _n(m.group(1))
    return None


def _say(session, text, line, lang, action, **extra):
    import conversation
    conversation.record_turn(session, text, session["state"], action=action)
    return conversation._reply(session, (line, line), action=action, line_lang=lang, intentional_repeat=True, **extra)


def before(session, text):
    """A reply that replaces the rules' turn, or None."""
    import conversation
    lang = session.get("language", "hi")
    if lang not in LANGS:
        return None
    pending = session.get("_excess_pending")
    if pending:
        if YES.search(text or ""):
            session.pop("_excess_pending")
            session["_excess_ok"] = True
            conversation.record_turn(session, text, session["state"], action="excess_confirmed")
            return {k: v for k, v in pending.items() if k != "_warning"}
        if NO.search(text or ""):
            session.pop("_excess_pending")
            conversation.record_turn(session, text, session["state"], action="excess_denied")
            return conversation._reply(session, conversation.EDIT_OPEN, edit_open=True, facts=dict(session["facts"]))
        return _say(session, text, pending["_warning"], lang, "excess_warning")
    if session["state"] not in conversation.COLLECT + (conversation.START, conversation.CONFIRM):
        return None
    big = _too_big(session, text or "")
    if big is not None:
        repeat = session.get("_too_big") == big
        session["_too_big"] = big
        return _say(session, text, (CANNOT if repeat else TOO_BIG)[lang], lang, "number_refused")
    if OT_WORD.search(text or "") and not session.get("_ot_named") and session["state"] in conversation.COLLECT \
            and session.get("facts") and "?" not in text and HAS_NUMBER.search(text) and not re.search(r"\b(kya|kitna|milta|milega|what|how much)\b", text, re.I):
        import observe
        seen = observe.extract(text, {"asking": conversation.SLOT_OF.get(session["state"])})
        if not any(o["type"] in ("overtime_hours", "overtime_days") or o.get("overtime") for o in seen):
            session["_ot_named"] = True
            return _say(session, text, OT_ASK[lang], lang, "overtime_named")
    return None


def after(session, reply):
    """Before the read-back: one warning when the advance or payments dwarf what was earned."""
    import conversation
    lang = session.get("language", "hi")
    if lang not in LANGS or reply.get("state") != conversation.CONFIRM or session.get("_excess_ok") \
            or session.get("_excess_pending"):
        return reply
    f, x = session["facts"], session.get("extras", {})
    if any(f.get(k) is None for k in ("days", "rate", "advance", "payments")):
        return reply
    if conversation.current_plan(session) or session.get("wage_plan"):
        return reply      # a monthly or weekly plan has its own "advance is more than the earnings" question
    earned = _earned(session, f, x)
    taken = (f["advance"] or 0) + (f["payments"] or 0)
    if not earned or taken <= 3 * earned:
        return reply
    from wage_math import format_inr
    alone = (f["advance"] or 0) > 3 * earned
    line = EXCESS[lang].format(what=WHAT["advance" if alone else "both"][lang],
                               big=format_inr(f["advance"] if alone else taken), earned=format_inr(earned))
    stash = dict(reply)
    stash["_warning"] = line
    session["_excess_pending"] = stash
    session["last_agent_text"] = line
    return {**reply, "agent_text": line, "speak_text": line, "action": "excess_warning"}


def _earned(session, f, x):
    """What the read-back will count as earned, from the same wage_math functions the calculation uses."""
    import conversation
    import derive
    from wage_math import calculate_wages
    ot = (x.get("overtime_hours", 0), x.get("overtime_rate", 0))
    plan = conversation.current_plan(session) or session.get("wage_plan")
    try:
        if plan:
            return derive.plan_case(plan, 0, 0, *ot, 0, 0)["expected"]
        return calculate_wages(f["days"], f["rate"], 0, 0, *ot)["expected"]
    except Exception:          # an incomplete plan: no warning, the read-back goes on as before
        return None
