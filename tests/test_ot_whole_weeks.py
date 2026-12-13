"""Live 13 Dec: "2 November se 25 November", 5 hours of overtime a week -> "× 4.29 हफ़्ते = क़रीब 21 घंटे".
24 days are 3 whole weeks and 3 days: 15 hours, and the 3 days are asked, never divided."""
import app as A

LINES = ["mujhe is mahine ka pagar nahi mila.", "2 November se 25 November", "har hafte 5 din", "Yeah. 18 din",
         "hafte ka ₹2,000", "ek hazaar advance mila", "0",
         "Overtime kiya tha. Har hafte 5 ghante overtime kiye the, aur har ghante ke ₹100 milte the."]


def talk(lines):
    cl = A.app.test_client()
    r = cl.post("/turn", json={"language": "hi", "mode": "scripted"}).get_json()
    sid, out = r["session_id"], [r]
    for t in lines:
        out.append(cl.post("/turn", json={"session_id": sid, "text": t, "mode": "scripted"}).get_json())
    return out, sid


def test_dates_give_whole_weeks_and_the_leftover_days_are_asked():
    out, sid = talk(LINES + ["nahi kiya", "haan"])
    assert "3 पूरे हफ़्ते हैं, और 3 दिन बचे हैं" in out[8]["agent_text"]
    assert "3 हफ़्ते, हफ़्ते में 5 घंटे — 15 घंटे" in out[9]["agent_text"]
    assert "आख़िरी 3 दिन का ओवरटाइम नहीं जोड़ा" in out[9]["agent_text"]
    assert out[-1]["case_data"]["outstanding"] == 7700
    x = A.SESSIONS[sid]["extras"]
    assert (x["ot_full_weeks"], x["ot_extra_days"]) == (3, 3) and all(type(x[k]) is int for k in ("ot_full_weeks", "ot_extra_days"))
    assert not any(n in o["agent_text"] for o in out for n in ("4.29", "4.3", "4.33", "कौन-सा महीना"))


def test_hours_in_the_leftover_days_are_added():
    out, _ = talk(LINES + ["2 ghante", "haan"])
    assert "आख़िरी 3 दिन: 2 घंटे। कुल 17 घंटे" in out[9]["agent_text"]
    assert out[-1]["case_data"]["outstanding"] == 7900


MULTI = ["3 mahine ki pagar nahi mili, mahine ke 10000", "har hafte 3 ghante overtime, 100 rupaye ghanta",
         "advance nahi", "kuch nahi mila"]


def test_several_months_ask_which_months_and_count_whole_weeks():
    for span, said in (("July se September", False), ("July", True)):
        out, sid = talk(MULTI + [span, "nahi", "haan"])
        assert "किस महीने से किस महीने तक" in out[4]["agent_text"]
        assert "13 पूरे हफ़्ते हैं, और 1 दिन बचे हैं" in out[5]["agent_text"]
        assert "13 हफ़्ते, हफ़्ते में 3 घंटे — 39 घंटे" in out[6]["agent_text"]
        assert ("जुलाई 2026 से सितंबर 2026 मान रहा हूँ" in out[6]["agent_text"]) is said
        assert out[-1]["case_data"]["outstanding"] == 33900
        assert not any(n in o["agent_text"] for o in out for n in ("4.43", "4.3", "4.33"))
