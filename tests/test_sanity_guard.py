"""Live 13 Dec: small talk started the wage flow, 2,535 days was taken, a ₹2 lakh advance on ₹2,535 earned went
straight to the read-back, and "do janm ka over time" was dropped. Guards around the rules; wage_math untouched."""
import app as A


def talk(lines, lang="hi"):
    cl = A.app.test_client()
    r = cl.post("/turn", json={"language": lang, "mode": "scripted"}).get_json()
    sid, out = r["session_id"], [r]
    for t in lines:
        out.append(cl.post("/turn", json={"session_id": sid, "text": t, "mode": "scripted"}).get_json())
    return out


def test_small_talk_and_a_no_never_get_the_days_question():
    out = talk(["main badhiya hoon, tu bata, kaisa hai?", "ji na hi"])
    assert all("कितने दिन" not in o["agent_text"] for o in out)
    assert "कितना पैसा बाकी है" in out[2]["agent_text"] and out[2]["state"] == "START"


def test_a_days_count_no_one_can_work_is_refused_then_refused_again():
    out = talk(["maine 2,535 din kaam kiya", "2,535 din", "6 din"])
    assert "बहुत बड़ी" in out[1]["agent_text"] and out[1]["state"] == "START"
    assert "हिसाब नहीं कर सकता" in out[2]["agent_text"]
    assert out[3]["state"] == "ASK_RATE"


def test_huge_daily_rate_and_huge_advance_are_refused():
    assert "बहुत बड़ी" in talk(["6 din kaam kiya, roz 25000"])[1]["agent_text"]
    assert "बहुत बड़ी" in talk(["6 din, roz 700", "50,00,000 advance"])[2]["agent_text"]


def test_advance_far_above_earned_is_asked_before_the_read_back():
    lines = ["1 din kaam kiya", "roz 2535", "2,00,000 advance liya", "5,00,000 mile"]
    out = talk(lines + ["nahi"])
    assert "एडवांस ₹2,00,000" in out[4]["agent_text"] and "₹2,535" in out[4]["agent_text"]
    assert out[5]["edit_open"] and not out[5].get("case_data")
    out = talk(lines + ["haan", "haan"])
    assert "कन्फ़र्म" in out[5]["agent_text"]
    assert out[6]["case_data"]["outstanding"] == 0


def test_an_unread_overtime_line_is_named_once_and_its_answer_kept():
    out = talk(["6 din kaam kiya, roz 700", "do janm ka over time kiya tha", "3 ghante, 100 rupaye ghanta",
                "advance nahi", "kuch nahi mila", "haan"])
    assert "ओवरटाइम का ज़िक्र" in out[2]["agent_text"]
    assert sum("ओवरटाइम का ज़िक्र" in o["agent_text"] for o in out) == 1
    assert out[-1]["case_data"]["outstanding"] == 4500
