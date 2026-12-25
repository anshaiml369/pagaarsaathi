"""The bounded claim: Tier 2 of the claim bounds (Tier 1, numbers no wage can have, is sanity_guard.py).

A claim that is plausible but outside the band, a daily rate above 2.5 × the minimum-wage floor or an outstanding
amount above ₹50,000, is still calculated and saved, but it is routed to a CA audit: no WhatsApp message to the
contractor. The status is worked out from the saved row's own numbers every time it is shown; nothing new is
stored, so the database schema and the sealed record are unchanged. PagaarSaathi bounds and routes; it decides
nothing about who is telling the truth."""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "minimum_wage.json"), encoding="utf-8") as fh:
    ENTRIES = json.load(fh)["entries"]
BAND_FACTOR = 2.5
CLAIM_CAP = 50000
PACK_LINE = ("PagaarSaathi bounds and routes. It does not decide whether the worker is telling the truth. "
             "The reviewer decides.")
NO_FINDING = "This case requires review against the contractor's records. The app makes no finding."


def band(trade="general"):
    return next((e for e in ENTRIES if e["trade"] == trade), ENTRIES[0])


def daily_equivalent(row):
    """The wage as a daily figure: the daily rate; a weekly wage over its days a week (6 when not said); a monthly
    wage over 26 days. Used only to compare against the band, never to calculate the claim."""
    unit, amount = row.get("wage_unit") or "day", row.get("wage_amount") or row.get("rate") or 0
    if unit == "week":
        return round(amount / (row.get("days_per_week") or 6))
    if unit == "month":
        return round(amount / 26)
    if unit == "day":
        return row.get("rate") or amount
    return None                                   # a lump sum for a job: compared by the outstanding cap only


def status(row):
    """'audit' or 'claimed', from the row's own numbers. An advance request is never audited."""
    if not row or row.get("intent") == "advance_request":
        return "claimed"
    b, daily = band(), daily_equivalent(row)
    if daily and daily > BAND_FACTOR * b["daily_min"]:
        return "audit"
    if (row.get("outstanding") or 0) > CLAIM_CAP:
        return "audit"
    return "claimed"


def source_label(lang="en"):
    b = band()
    if b.get("source_url"):
        return b["source_url"]
    return {"hi": "[UNVERIFIED] अनुमानित न्यूनतम सीमा, राज्य की सूची अभी नहीं जोड़ी गई",
            "mr": "[UNVERIFIED] अंदाजे किमान मर्यादा, राज्याची यादी अजून जोडलेली नाही",
            "gu": "[UNVERIFIED] અંદાજિત લઘુત્તમ મર્યાદા, રાજ્યની યાદી હજી ઉમેરાઈ નથી"}.get(
        lang, "[UNVERIFIED] conservative floor, the state schedule is not added yet")


def comparison(row, lang="en"):
    """"Claimed ₹2,535 a day against a band of ₹350–₹875 a day (source)", in the session's language."""
    from wage_math import format_inr
    b, daily = band(), daily_equivalent(row)
    lo, hi = format_inr(b["daily_min"]), format_inr(round(BAND_FACTOR * b["daily_min"]))
    src = source_label(lang)
    if daily is None or daily <= BAND_FACTOR * b["daily_min"]:
        owed = format_inr(row.get("outstanding") or 0)
        cap = format_inr(CLAIM_CAP)
        return {"hi": f"दावा {owed}, सीमा {cap} से ऊपर। ({src})", "mr": f"दावा {owed}, मर्यादा {cap} पेक्षा जास्त. ({src})",
                "gu": f"દાવો {owed}, મર્યાદા {cap} કરતાં વધુ. ({src})"}.get(
            lang, f"Claimed {owed} outstanding, above the {cap} cap. ({src})")
    d = format_inr(daily)
    return {"hi": f"दावा {d} रोज़, जबकि सीमा {lo}–{hi} रोज़ है। ({src})",
            "mr": f"दावा {d} रोज, तर मर्यादा {lo}–{hi} रोज आहे. ({src})",
            "gu": f"દાવો {d} રોજ, જ્યારે મર્યાદા {lo}–{hi} રોજ છે. ({src})"}.get(
        lang, f"Claimed {d} a day against a band of {lo}–{hi} a day. ({src})")


WORDS = {
    "band": {"hi": "ऑडिट ज़रूरी — दावा तय सीमा से ऊपर है। यह केस ठेकेदार को नहीं, सीए के पास जाता है।",
             "en": "Audit required — the claim is above the statutory band. This case goes to a CA, not to the contractor.",
             "mr": "ऑडिट आवश्यक — दावा ठरलेल्या मर्यादेपेक्षा जास्त आहे. हा केस ठेकेदाराकडे नाही, सीएकडे जातो.",
             "gu": "ઑડિટ જરૂરી — દાવો નક્કી મર્યાદા કરતાં વધુ છે. આ કેસ ઠેકેદાર પાસે નહીં, સીએ પાસે જાય છે."},
    "no_message": {"hi": "यह दावा ऑडिट के लिए भेजना है। सीए या मुख्य मालिक ठेकेदार की किताबें देखेगा।",
                   "en": "This claim goes for audit. A CA or the principal employer will check the contractor's books.",
                   "mr": "हा दावा ऑडिटसाठी पाठवायचा आहे. सीए किंवा मुख्य मालक ठेकेदाराची पुस्तकं तपासेल.",
                   "gu": "આ દાવો ઑડિટ માટે મોકલવાનો છે. સીએ અથવા મુખ્ય માલિક ઠેકેદારના ચોપડા તપાસશે."},
    "pack": {"hi": "ऑडिट पैक डाउनलोड करें", "en": "Download audit pack", "mr": "ऑडिट पॅक डाउनलोड करा",
             "gu": "ઑડિટ પૅક ડાઉનલોડ કરો"},
    "filter": {"all": "All", "claimed": "Claimed", "audit": "Audit"},
}


def word(key, lang):
    w = WORDS[key]
    code = "en" if lang == "en-mix" else lang
    return w.get(code, w["hi"])
