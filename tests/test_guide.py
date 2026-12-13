"""The first-visit guide on /: hidden until guide.js shows it, words in the session language, a real QR."""
import json

import app as app_module
import guide


def test_pick_lang():
    assert guide.pick_lang("en", None) == "en" and guide.pick_lang("en-mix", None) == "en"
    assert guide.pick_lang(None, "en-US,en;q=0.9") == "en"
    assert guide.pick_lang(None, "mr-IN") == "mr" and guide.pick_lang("gu", "en") == "gu"
    assert guide.pick_lang(None, None) == "hi" and guide.pick_lang("ta", "en") == "hi"     # beta: Hindi


def test_overlay_is_hidden_without_javascript_and_has_a_real_qr():
    cl = app_module.app.test_client()
    page = cl.get("/?lang=gu").get_data(as_text=True)
    assert '<div id="guide" class="guide"' in page and " hidden>" in page.split('<div id="guide"')[1].split("\n")[0]
    assert '<body class="choosing">' in page                                   # no JS: the chooser shows, the app waits
    assert "Code on Wages 2019 §14" in page and 'href="data:image/png;base64,' in page
    assert 'data-url="https://pagarsaathi.up.railway.app/how"' in page          # a new browser has no case yet
    assert "guide.js" in page and "onboard.js" not in page


def test_every_language_is_sent_and_the_chooser_names_it_in_english():
    page = app_module.app.test_client().get("/").get_data(as_text=True)
    words = json.loads(page.split('id="guide-words">')[1].split("</script>")[0])
    assert words["gu"]["said"] == "છ દિવસ કામ કર્યું, રોજ 700" and words["en"]["sealed"] == "Record sealed"
    assert words["hi"]["said"] == "छह दिन काम किया, रोज़ 700" and words["mr"]["scan"] == "स्कॅन करून बघा"
    for name in ("Hindi", "English", "Marathi", "Gujarati"):
        assert f'<small class="lang-en" lang="en">{name}</small>' in page


def test_the_guide_holds_on_its_last_frame_until_a_tap():
    js = open("static/guide.js").read()
    assert "setTimeout(close" not in js                     # nothing closes the guide on a timer
    assert "getElementById('guide-start').onclick = close" in js
    assert "getElementById('guide-skip').onclick = close" in js
