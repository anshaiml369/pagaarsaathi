"""The input labels: the microphone (the main input), the text box under it (the second input) and the badge that
says how each turn arrived. The microphone records audio that Sarvam Saaras turns into text; typing sends the text
as it is. The app receives text either way. bn, kn, pa, ta, te are beta: they use the Hindi labels."""
_BETA = ("bn", "kn", "pa", "ta", "te")
_W = {
    "board_label": {"en-mix": "Or type", "hi": "या टाइप करें", "mr": "किंवा टाइप करा", "gu": "અથવા ટાઇપ કરો"},
    "board_sub": {"en-mix": "", "hi": "", "mr": "", "gu": ""},
    "ptt_alt": {"en-mix": "Speak", "hi": "बोलिए", "mr": "बोला", "gu": "બોલો"},
    "ptt_alt_caption": {"en-mix": "Tap the mic and speak", "hi": "माइक दबाइए और बोलिए", "mr": "माइक दाबा आणि बोला",
                        "gu": "માઇક દબાવો અને બોલો"},
    # the internal source name "wispr_flow" is kept for sealed cases; on screen it means a typed turn
    "via_flow": {"en-mix": "via typed", "hi": "टाइप करके", "mr": "टाइप करून", "gu": "ટાઇપ કરીને"},
    "via_mic": {"en-mix": "via mic", "hi": "माइक से", "mr": "माइकने", "gu": "માઇકથી"},
    "summary": {"en-mix": "This case was recorded {x}. The product received text either way.",
                "hi": "यह केस {x} दर्ज हुआ। ऐप को दोनों तरह से लिखा हुआ टेक्स्ट ही मिलता है।",
                "mr": "ही केस {x} नोंदली गेली. ॲपला दोन्ही प्रकारे मजकूरच मिळतो.",
                "gu": "આ કેસ {x} નોંધાયો. એપને બંને રીતે લખાણ જ મળે છે."},
    "both": {"en-mix": "via mic and typed", "hi": "माइक से और टाइप करके", "mr": "माइकने आणि टाइप करून",
             "gu": "માઇકથી અને ટાઇપ કરીને"},
}
W = {k: {**v, **{b: v["hi"] for b in _BETA}} for k, v in _W.items()}
LANGS = tuple(W["via_flow"])


def words(lang):
    lang = lang if lang in LANGS else ("en-mix" if lang == "en" else "hi")
    return {k: v[lang] for k, v in W.items()}


def all_words():
    return {lang: words(lang) for lang in LANGS}


def label(source, lang):
    """The badge for one turn: "via typed" / "via mic" in the case's language; "" for an older turn."""
    w = words(lang)
    return {"wispr_flow": w["via_flow"], "microphone": w["via_mic"]}.get(source or "", "")
