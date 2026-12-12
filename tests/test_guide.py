"""The first-visit guide on /: hidden until guide.js shows it, words in the session language, a real QR."""
import app as app_module
import guide


def test_pick_lang():
    assert guide.pick_lang("en", None) == "en" and guide.pick_lang("en-mix", None) == "en"
    assert guide.pick_lang(None, "en-US,en;q=0.9") == "en"
    assert guide.pick_lang(None, "mr-IN") == "mr" and guide.pick_lang("gu", "en") == "gu"
    assert guide.pick_lang(None, None) == "hi" and guide.pick_lang("ta", "en") == "hi"     # beta: Hindi


def test_overlay_is_hidden_without_javascript_and_has_a_real_qr():
    cl = app_module.app.test_client()
    page = cl.get("/?lang=hi").get_data(as_text=True)
    assert '<div id="guide" class="guide"' in page and " hidden>" in page.split('<div id="guide"')[1].split("\n")[0]
    assert "रिकॉर्ड पक्का" in page and "Code on Wages 2019 §14" in page and 'href="data:image/png;base64,' in page
    assert 'data-url="https://pagarsaathi.up.railway.app/how"' in page          # a new browser has no case yet
    assert "guide.js" in page and "onboard.js" not in page


def test_english_and_marathi():
    cl = app_module.app.test_client()
    assert "Record sealed" in cl.get("/?lang=en").get_data(as_text=True)
    assert "स्कॅन करून बघा" in cl.get("/", headers={"Accept-Language": "mr-IN"}).get_data(as_text=True)
