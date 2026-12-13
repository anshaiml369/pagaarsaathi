"""Before the worker has said anything about pay, no wage question is asked.

"Hello", "I need help", "I have a question": the app says what it helps with and waits. Once a line carries a
wage signal (pay, wage, advance, overtime, contractor, pagar, mazdoori, a number, ...) or a yes to "shall we talk
about the money?", the wage flow starts as before and this gate never runs again in the session.
Non-wage turns in a row: 1st the offer, 2nd "what would you like to know?", 3rd India Labourline once, then a
short "I'm here". Hindi, English, Marathi and Gujarati; the five beta languages keep the old flow."""
import re

LANGS = ("hi", "en-mix", "mr", "gu")

SIGNAL = re.compile(
    r"\d|₹|\brs\.?\b|rupe|paisa|paise|paisaa|pay|paid|salary|wage|money|advance|overtime|over time|contractor|"
    r"thekedar|theka|thekedaar|seth|malik|owner|employer|pagar|pagaar|mazdoori|majdoori|mazduri|majuri|mazoori|"
    r"tankha|tankhwa|vetan|hisaab|hisab|hishob|kaam|kam kiya|work|job|kharcha|udhar|less|short|cut|katauti|"
    r"\bdin\b|\bdino\b|\bdinon\b|\bday|\bweek|\bmonth|hafta|hafte|mahina|mahine|mahino|\broz\b|\bdaily\b|"
    r"\b(ek|do|teen|char|chaar|paanch|panch|chhe|chhah|che|saat|aath|nau|das|sau|hazaar|hazar|lakh)\b|"
    r"हफ़्त|हफ्त|महीन|रोज़|रोज|दिवस|आठवड|महिन|"
    r"દિવસ|અઠવાડિ|મહિન|રોજ|"
    r"दिन|पगार|मज़दूरी|मजदूरी|मजुरी|पैस|पैशा|रुपय|रुपये|ठेकेदार|ठेकेदारा|एडवांस|ॲडव्हान्स|ओवरटाइम|ओव्हरटाइम|वेतन|तनख|"
    r"हिसाब|हिशोब|काम|कटौती|मालिक|सेठ|"
    r"પગાર|મજૂરી|પૈસા|રૂપિયા|ઠેકેદાર|એડવાન્સ|ઓવરટાઇમ|હિસાબ|કામ|પગારે|શેઠ|માલિક",
    re.I)
YES = re.compile(r"^\W*(yes|yeah|ok|okay|sure|haan|haa|han|ha|hanji|haanji|ji|theek hai|thik hai|chalo|ho|hoy|"
                 r"हाँ|हां|हा|जी|ठीक है|चलो|हो|होय|ચાલો|હા|હાં|બરાબર)\b", re.I)

OFFER = {"hi": "मैं मज़दूरी, एडवांस और मज़दूरों के अधिकारों में मदद करता हूँ। पैसों की बात करें?",
         "en-mix": "I help with wages, advances and labour rights. Shall we talk about the money?",
         "mr": "मी मजुरी, ॲडव्हान्स आणि कामगारांच्या हक्कांमध्ये मदत करतो. पैशांबद्दल बोलूया का?",
         "gu": "હું મજૂરી, એડવાન્સ અને મજૂરોના અધિકારોમાં મદદ કરું છું. પૈસાની વાત કરીએ?"}
ASK = {"hi": "मैं मज़दूरी के हिसाब में मदद करता हूँ। बताइए, आपका कितना पैसा बाकी है?",
       "en-mix": "I help work out unpaid wages. Tell me, how much money are you still owed?",
       "mr": "मी मजुरीच्या हिशोबात मदत करतो. सांगा, तुमचे किती पैसे बाकी आहेत?",
       "gu": "હું મજૂરીના હિસાબમાં મદદ કરું છું. કહો, તમારા કેટલા પૈસા બાકી છે?"}
# "ji na hi", "nahi ji": a no is never a yes to "shall we talk about the money?" (live, 13 Dec)
NO = re.compile(r"\b(na|nahi|nahin|nai|no|nope|nako|nathi)\b|नहीं|नही|नको|નથી|\bना\b|\bના\b", re.I)
HELPLINE = {"hi": "मदद के लिए इंडिया लेबरलाइन पर फ़ोन कीजिए: 1800-833-9020, टोल-फ़्री। जब पैसों की बात करनी हो, बताइए।",
            "en-mix": "For help, call India Labourline on 1800-833-9020, toll-free. Tell me whenever you want to talk about your pay.",
            "mr": "मदतीसाठी इंडिया लेबरलाइनला फोन करा: 1800-833-9020, टोल-फ्री. पैशांबद्दल बोलायचं असेल तेव्हा सांगा.",
            "gu": "મદદ માટે ઇન્ડિયા લેબરલાઇન પર ફોન કરો: 1800-833-9020, ટોલ-ફ્રી. પૈસાની વાત કરવી હોય ત્યારે કહો."}
HERE = {"hi": "मैं यहीं हूँ।", "en-mix": "I'm here.", "mr": "मी इथेच आहे.", "gu": "હું અહીં જ છું."}


def is_wage(text):
    return bool(SIGNAL.search(text or "")) or (bool(YES.search(text or "")) and not NO.search(text or ""))


def check(session, text):
    """The reply for a non-wage line before the wage flow has started, or None (go on as before)."""
    import conversation
    lang = session.get("language", "hi")
    if session.get("wage_open") or lang not in LANGS or session.get("facts") or session["state"] not in (conversation.START, conversation.ASK_DAYS) \
            or len(session.get("turns") or []) > 6:
        return None
    if any(t.get("action") != "opening_gate" for t in session.get("turns") or []):
        return None                          # something else already happened (a law answer, a menu): not an opening
    if is_wage(text):
        session["wage_open"] = True
        return None
    n = session["_nonwage"] = session.get("_nonwage", 0) + 1
    if n == 1:
        line = OFFER[lang]
    elif n == 2:
        line = ASK[lang]
    elif not session.get("_helpline_given"):
        session["_helpline_given"] = True
        line = HELPLINE[lang]
    else:
        line = HERE[lang]
    conversation.record_turn(session, text, session["state"], action="opening_gate")
    return conversation._reply(session, (line, line), action="opening_gate", line_lang=lang, intentional_repeat=True)
