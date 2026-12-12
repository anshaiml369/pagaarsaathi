"""The first-visit animated guide on / (templates/guide.html): its words in the session language and its QR.

The QR is real: the /verify link of this browser's last saved case, or /how when there is none."""
import database
import verify

WORDS = {
    "hi": {"said": "छह दिन काम किया, रोज़ 700", "sealed": "रिकॉर्ड पक्का", "scan": "स्कैन करके देखो",
           "skip": "छोड़ें", "start": "शुरू करें", "label": "PagarSaathi कैसे काम करता है"},
    "en": {"said": "Worked six days, 700 a day", "sealed": "Record sealed", "scan": "Scan to check",
           "skip": "Skip", "start": "Start", "label": "How PagarSaathi works"},
    "mr": {"said": "सहा दिवस काम केलं, रोज 700", "sealed": "रेकॉर्ड पक्का", "scan": "स्कॅन करून बघा",
           "skip": "वगळा", "start": "सुरू करा", "label": "PagarSaathi कसं काम करतं"},
    "gu": {"said": "છ દિવસ કામ કર્યું, રોજ 700", "sealed": "રેકોર્ડ પાક્કો", "scan": "સ્કેન કરીને જુઓ",
           "skip": "છોડો", "start": "શરૂ કરો", "label": "PagarSaathi કેવી રીતે કામ કરે છે"},
}
CITE = "Code on Wages 2019 §14"


def pick_lang(query_lang, accept_language):
    """?lang= first, then the browser's first language; English only when asked for, else Hindi (and the beta five)."""
    for raw in (query_lang or "", (accept_language or "").split(",")[0]):
        code = raw.strip().lower()
        for key, prefix in (("en", "en"), ("mr", "mr"), ("gu", "gu"), ("hi", "hi")):
            if code.startswith(prefix):
                return key
        if code:
            return "hi"
    return "hi"


def qr_target(owner):
    for row in database.list_cases(owner):
        if row.get("case_hash") and row.get("reference_id"):
            return verify.url(row)
    return verify.base_url().rstrip("/") + "/how"


def context(query_lang, accept_language, owner):
    lang = pick_lang(query_lang, accept_language)
    w = WORDS[lang]
    target = qr_target(owner)
    said = w["said"]
    step = 2.0 / max(len(said), 1)                   # the phrase is typed out over 3.0–5.0 s
    letters = [(ch, round(3.0 + i * step, 3)) for i, ch in enumerate(said)]
    return {"g_lang": lang, "g": w, "g_cite": CITE, "g_qr": verify.qr_data_uri(target), "g_qr_url": target,
            "g_letters": letters}
