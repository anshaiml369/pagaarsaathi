"""Before the worker says anything about pay, no wage question: an offer, a question, the helpline once, then quiet."""
import pytest

import app as A


def talk(lang, *lines):
    cl = A.app.test_client()
    r = cl.post("/turn", json={"language": lang}).get_json()
    sid, out = r["session_id"], [r]
    for t in lines:
        out.append(cl.post("/turn", json={"session_id": sid, "text": t, "mode": "scripted"}).get_json())
    return out


@pytest.mark.parametrize("lang,offer,ask", [
    ("en-mix", "Shall we talk about the money?", "Tell me, what would you like to know?"),
    ("hi", "पैसों की बात करें?", "बताइए, आपको क्या जानना है?"),
    ("mr", "पैशांबद्दल बोलूया का?", "सांगा, तुम्हाला काय जाणून घ्यायचं आहे?"),
    ("gu", "પૈસાની વાત કરીએ?", "કહો, તમારે શું જાણવું છે?"),
])
def test_hello_three_times_never_asks_a_wage_question(lang, offer, ask):
    out = talk(lang, "Hello", "Hello", "Hello", "Hello")
    assert offer in out[1]["agent_text"] and out[2]["agent_text"] == ask
    assert "1800-833-9020" in out[3]["agent_text"] and "1800-833-9020" not in out[4]["agent_text"]
    assert sum("1800-833-9020" in o["agent_text"] for o in out) == 1
    assert all(o["state"] == "START" for o in out[1:])


def test_a_wage_statement_after_hello_starts_the_wage_flow():
    out = talk("en-mix", "Hello", "I haven't received my monthly wage")
    assert out[2]["state"] != "START" and "Shall we talk" not in out[2]["agent_text"]


def test_yes_to_the_offer_starts_the_wage_flow():
    out = talk("en-mix", "I need help", "yes")
    assert out[2]["state"] != "START"


@pytest.mark.parametrize("line", ["6 din kaam kiya", "das din", "thekedar ne paise nahi diye", "roz 700",
                                  "I took ₹3,000 advance", "पगार नहीं मिला", "પગાર નથી મળ્યો"])
def test_wage_signals_pass_straight_through(line):
    import opening_gate
    assert opening_gate.is_wage(line)


@pytest.mark.parametrize("line", ["Hello", "I have a question", "I need help", "I am not getting it", "namaste"])
def test_non_wage_lines_are_held(line):
    import opening_gate
    assert not opening_gate.is_wage(line)
