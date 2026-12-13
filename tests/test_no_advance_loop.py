"""Live 13 Dec: a monthly wage said over several lines asked the advance three or four times in a row.
'per month' again now gets the period question, and '20 days' after it is the days worked, acknowledged."""
import pytest

import app as A


def talk(lang, lines):
    cl = A.app.test_client()
    r = cl.post("/turn", json={"language": lang, "mode": "scripted"}).get_json()
    sid, out = r["session_id"], [r]
    for t in lines:
        out.append(cl.post("/turn", json={"session_id": sid, "text": t, "mode": "scripted"}).get_json())
    return out


def advance_runs(out):
    """The longest run of consecutive agent lines that ask about the advance."""
    words = ("advance", "before the work", "before or during", "एडवांस", "पहले", "बीच में", "ॲडव्हान्स", "आधी", "मध्ये")
    best = run = 0
    for o in out:
        run = run + 1 if any(w in o["agent_text"] for w in words) and not o.get("case_data") else 0
        best = max(best, run)
    return best


@pytest.mark.parametrize("lang,lines,owed", [
    ("en-mix", ["Hello", "I haven't received my monthly wage", "₹10,000", "per month", "3 nov to 27 nov", "20 days",
                "no advance", "nothing received", "haan"], 8000),
    ("mr", ["नमस्कार", "मला महिन्याचा पगार मिळाला नाही", "10000", "महिन्याचा", "3 नोव्हेंबर ते 27 नोव्हेंबर", "20 दिवस",
            "ॲडव्हान्स नाही", "काही मिळालं नाही", "हो"], 8000),
])
def test_dates_case_never_asks_the_advance_twice_in_a_row(lang, lines, owed):
    out = talk(lang, lines)
    assert out[-1]["case_data"]["outstanding"] == owed
    assert advance_runs(out) == 1
    assert not any(o["agent_text"].startswith(("Once more", "As I said")) for o in out)


def test_per_month_again_gets_the_period_question():
    out = talk("en-mix", ["I haven't received my monthly wage", "₹10,000", "per month"])
    assert out[3]["agent_text"].startswith("Got it, a monthly wage. From which date to which date")


def test_days_after_the_month_are_acknowledged_not_once_more():
    out = talk("en-mix", ["Hello", "I haven't received my monthly wage", "₹10,000", "per month", "October 2026", "20 days",
                          "no advance", "nothing received", "haan"])
    assert out[6]["agent_text"].startswith("Got it, 20 days.")
    assert out[-1]["case_data"]["outstanding"] == 9091
    assert not any("Once more" in o["agent_text"] for o in out)
