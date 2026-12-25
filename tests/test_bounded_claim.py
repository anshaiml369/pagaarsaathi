"""The bounded claim: above 2.5 × the (UNVERIFIED) minimum-wage floor, or above ₹50,000 owed, a case is calculated and
saved but routed to a CA audit: no WhatsApp to the contractor, a red band on the case page, an audit pack. No schema
change: the status is worked out from the saved row's own numbers."""
import re

import app as A
import bound
import compliance


def run(lang, lines):
    c = A.app.test_client()
    r = c.post("/turn", json={"language": lang, "mode": "scripted"}).get_json()
    sid = r["session_id"]
    for t in lines:
        r = c.post("/turn", json={"session_id": sid, "text": t, "mode": "scripted"}).get_json()
    d = c.post("/actions", json={"session_id": sid, "actions": ["save", "message"]}).get_json()
    return c, r, d


def test_the_compound_stays_claimed_with_its_whatsapp_message():
    c, r, d = run("en-mix", ["I worked one full week. They pay me ₹5,000 a week. I also did 7 hours of overtime at ₹500 per hour",
                             "I took ₹3,000 advance, I got nothing else", "Yes"])
    assert r["case_data"]["outstanding"] == 5500 and r["case_status"] == "claimed"
    assert d["whatsapp_url"] and "audit-band" not in c.get(f"/case/{d['reference_id']}").get_data(as_text=True)


def test_2535_a_day_is_calculated_and_routed_to_audit():
    c, r, d = run("hi", ["1 din kaam kiya", "roz 2535", "advance nahi", "kuch nahi mila", "haan"])
    assert r["case_status"] == "audit" and "ऑडिट के लिए" in r["agent_text"]
    assert ("message", False) in [(x["action"], x["ok"]) for x in d["results"]] and not d.get("whatsapp_url")
    html = c.get(f"/case/{d['reference_id']}").get_data(as_text=True)
    assert 'id="audit-band"' in html and "₹350–₹875" in html and "[UNVERIFIED]" in html
    pdf = c.get(f"/case/{d['reference_id']}/audit-pack.pdf")
    assert pdf.status_code == 200 and pdf.data[:4] == b"%PDF"
    c.set_cookie(compliance.COOKIE, compliance.token())
    page = c.get("/compliance?status=audit").get_data(as_text=True)
    assert d["reference_id"] in page and 'class="pill-audit"' in page
    assert d["reference_id"] not in c.get("/compliance?status=claimed").get_data(as_text=True)


def test_a_rate_no_wage_can_have_is_refused_not_calculated():
    c = A.app.test_client()
    sid = c.post("/turn", json={"language": "hi", "mode": "scripted"}).get_json()["session_id"]
    r = c.post("/turn", json={"session_id": sid, "text": "6 din kaam kiya, roz 2,00,000", "mode": "scripted"}).get_json()
    assert "बहुत बड़ी" in r["agent_text"] and not r.get("case_status")


def test_the_band_is_labelled_unverified_and_the_pack_line_is_verbatim():
    assert bound.band()["status"] == "UNVERIFIED" and bound.band()["source_url"] is None
    assert bound.PACK_LINE == ("PagaarSaathi bounds and routes. It does not decide whether the worker is telling the truth. "
                               "The reviewer decides.")
