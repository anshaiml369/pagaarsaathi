"""On screen "PagaarSaathi" (or the script's own spelling); spoken, always two words, so no voice says "Pagar Pagar"."""
import pytest

import app as A


@pytest.mark.parametrize("lang,spoken", [("hi", "पगार साथी"), ("en-mix", "Pagaar Saathi"), ("mr", "पगार साथी"),
                                         ("gu", "પગાર સાથી"), ("bn", "পগার সাথী")])
def test_the_greeting_speaks_the_name_as_two_words(lang, spoken):
    r = A.app.test_client().post("/turn", json={"language": lang, "mode": "scripted"}).get_json()
    assert spoken in r["speak_text"] and "PagaarSaathi" not in r["speak_text"]


def test_the_screen_keeps_the_brand_spelling():
    r = A.app.test_client().post("/turn", json={"language": "en-mix", "mode": "scripted"}).get_json()
    assert "PagaarSaathi" in r["agent_text"] and "Pagaar Saathi" not in r["agent_text"]   # the screen never shows the spoken spelling
    assert "PagaarSaathi" in A.app.test_client().get("/").get_data(as_text=True)
