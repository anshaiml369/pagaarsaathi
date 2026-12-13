"""The 24-hour follow-up stays on the saved case. Live bug, PS-2026-0062: "usne paise de diye, par aadhe hi diye", then
"Draft banaiye" -> "आपने कितने दिन काम किया?". An action word now opens that case's own actions; what the contractor did
is kept on the case; only "naya hisaab" starts a new calculation; no follow-up turn asks for the days."""
import pytest

import agent_llm
import app as app_module
import database

CASE = ["18 din kaam kiya", "roz 200", "advance 500", "aur kuch nahi mila", "haan"]
DAYS_Q = ("कितने दिन", "kitne din", "how many days")


@pytest.fixture()
def cl(monkeypatch):
    monkeypatch.setattr(app_module, "env_key", lambda name: None)
    monkeypatch.setattr(agent_llm, "enabled", lambda: False)
    return app_module.app.test_client()


def followup(cl, lang="hi"):
    sid = cl.post("/turn", json={"language": lang}).get_json()["session_id"]
    for t in CASE:
        cl.post("/turn", json={"session_id": sid, "text": t})
    ref = cl.post("/actions", json={"session_id": sid, "actions": ["save"]}).get_json()["reference_id"]
    row = database.get_case(sid)
    assert (row["days"], row["rate"], row["advance"], row["outstanding"]) == (18, 200, 500, 3100)
    r = cl.post("/turn", json={"language": lang, "prior_session": sid, "demo_followup": True}).get_json()
    assert r["state"] == "FOLLOWUP" and r["session_id"] == sid      # the follow-up works on the case's own record
    return sid, ref, r


def say(cl, sid, text):
    r = cl.post("/turn", json={"session_id": sid, "text": text}).get_json()
    assert not any(q in r["agent_text"].lower() for q in DAYS_Q), r["agent_text"]
    assert r["state"] not in ("ASK_DAYS", "ASK_RATE", "ASK_ADVANCE", "ASK_PAYMENTS"), r["state"]
    return r


def test_the_live_bug_transcript_drafts_from_the_saved_case(cl):
    sid, ref, _ = followup(cl)
    r = say(cl, sid, "usne paise de diye, par aadhe hi diye.")
    assert "आधा-अधूरा भुगतान" in r["agent_text"] and "आगे क्या करें" in r["agent_text"]
    assert r["state"] == "ASK_SEND" and r["case_data"]["outstanding"] == 3100       # the three options, this case
    log = database.get_case(sid)["followup_log"][-1]
    assert log["contractor_said"] == "usne paise de diye, par aadhe hi diye." and log["paid_partial"] is True
    assert log["amount_if_stated"] is None and log["date"]
    r = say(cl, sid, "Draft banaiye.")
    assert r["agent_text"] == "ठीक है, इसी केस के लिए ड्राफ़्ट तैयार करता हूँ।"
    assert r["state"] == "ASK_SEND" and r["actions_checked"] == ["complaint"] and r["case_data"]["outstanding"] == 3100
    r = say(cl, sid, "haan")
    row = database.get_case(sid)
    draft = r["followup_draft"]
    assert ref in draft and row["case_hash"][:16] in draft and "3,100" in draft and "18" in draft
    assert database.get_case(sid)["outstanding"] == 3100                                   # never recalculated
    assert len([c for c in database.list_cases(None) if c.get("case_hash") == row["case_hash"]]) <= 1


def test_the_do_it_button_acts_on_the_same_case(cl):
    sid, ref, _ = followup(cl)
    say(cl, sid, "Draft banaiye.")
    d = cl.post("/actions", json={"session_id": sid, "actions": ["complaint", "save"]}).get_json()
    assert d["reference_id"] == ref and ref in d["escalation_draft"]


def test_whatsapp_bhejo_opens_the_message_for_the_saved_case(cl):
    sid, ref, _ = followup(cl)
    r = say(cl, sid, "WhatsApp bhejo")
    assert r["actions_checked"] == ["message"] and "मैसेज" in r["agent_text"] and r["state"] == "ASK_SEND"
    r = say(cl, sid, "haan")
    assert "3,100" in r["message_draft"] and ref in r["message_draft"]


def test_a_bare_haan_asks_what_next(cl):
    sid, _, _ = followup(cl)
    r = say(cl, sid, "haan")
    assert r["agent_text"] == "आगे क्या करें — व्हाट्सऐप, शिकायत, या केस सेव?" and r["state"] == "ASK_SEND"


def test_naya_hisaab_alone_starts_fresh_on_a_new_record(cl):
    sid, _, _ = followup(cl)
    r = cl.post("/turn", json={"session_id": sid, "text": "naya hisaab karna hai"}).get_json()
    assert r["state"] == "START" and r["session_id"] != sid and not r["case_data"]
    assert "नया हिसाब" in r["agent_text"]
    r = cl.post("/turn", json={"session_id": r["session_id"], "text": "12 din kaam kiya"}).get_json()
    assert r["state"] != "FOLLOWUP"                                     # the wage flow, on its own record
    assert database.get_case(sid)["outstanding"] == 3100


def test_english_follow_up_keeps_the_case(cl):
    sid, _, _ = followup(cl, "en-mix")
    r = say(cl, sid, "he paid only half")
    assert r["agent_text"] == "Noted. The contractor made a partial payment. What next — WhatsApp, complaint, or save the case?"
    r = say(cl, sid, "make the complaint draft")
    assert r["agent_text"] == "Okay, I will prepare the complaint draft for this same case."


def test_the_case_page_shows_what_the_contractor_said(cl):
    sid, ref, _ = followup(cl)
    say(cl, sid, "usne paise de diye, par aadhe hi diye.")
    body = cl.get(f"/case/{ref}").get_data(as_text=True)
    assert "ठेकेदार ने" in body and "usne paise de diye, par aadhe hi diye." in body and "अधूरा भुगतान: हाँ" in body
