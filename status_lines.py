"""The short status lines shown under the agent's question and spoken aloud (the worker may not read): one per kind,
in the session language. The words on screen are the words spoken.

    thinking  - a reply is on its way          ("Ek minute, main dekh raha hoon.")
    no_input  - nothing came in                ("Aapki awaaz nahi aayi. Phir se boliye.")
    wrong     - an option that does not fit    ("Yeh vikalp sahi nahi hai. Phir chuniye.")
    again     - heard, but not understood      ("Sun nahi paya, phir se boliye.")
    server    - nothing came back (worded like no_input: the worker is never told about a server)

The beta five (bn, kn, pa, ta, te) are written by the build and have no native review yet.
"""

KINDS = ("thinking", "no_input", "wrong", "again", "server")

LINES = {
    "hi": {"thinking": "एक मिनट, मैं देख रहा हूँ।", "no_input": "आवाज़ नहीं आई। फिर से बोलिए, मैं सुन रहा हूँ।",
           "wrong": "यह विकल्प सही नहीं है। फिर चुनिए।", "again": "आवाज़ नहीं आई। फिर से बोलिए, मैं सुन रहा हूँ।",
           "server": "आवाज़ नहीं आई। फिर से बोलिए, मैं सुन रहा हूँ।"},
    "en-mix": {"thinking": "One minute, I am checking.", "no_input": "I did not hear that. Please say it again, I am listening.",
               "wrong": "That option is not right. Please choose again.", "again": "I did not hear that. Please say it again, I am listening.",
               "server": "I did not hear that. Please say it again, I am listening."},
    "mr": {"thinking": "एक मिनिट, मी बघतोय.", "no_input": "आवाज आला नाही. पुन्हा बोला, मी ऐकतोय.",
           "wrong": "हा पर्याय बरोबर नाही. पुन्हा निवडा.", "again": "आवाज आला नाही. पुन्हा बोला, मी ऐकतोय.",
           "server": "आवाज आला नाही. पुन्हा बोला, मी ऐकतोय."},
    "gu": {"thinking": "એક મિનિટ, હું જોઉં છું.", "no_input": "અવાજ આવ્યો નહીં. ફરી બોલો, હું સાંભળું છું.",
           "wrong": "આ વિકલ્પ સાચો નથી. ફરી પસંદ કરો.", "again": "અવાજ આવ્યો નહીં. ફરી બોલો, હું સાંભળું છું.",
           "server": "અવાજ આવ્યો નહીં. ફરી બોલો, હું સાંભળું છું."},
    "bn": {"thinking": "এক মিনিট, আমি দেখছি।", "no_input": "আপনার আওয়াজ আসেনি। আবার বলুন।",
           "wrong": "এই বিকল্পটি ঠিক নয়। আবার বাছুন।", "again": "শুনতে পাইনি, আবার বলুন।",
           "server": "আপনার আওয়াজ আসেনি। আবার বলুন।"},
    "kn": {"thinking": "ಒಂದು ನಿಮಿಷ, ನಾನು ನೋಡುತ್ತಿದ್ದೇನೆ.", "no_input": "ನಿಮ್ಮ ಧ್ವನಿ ಬರಲಿಲ್ಲ. ಮತ್ತೆ ಹೇಳಿ.",
           "wrong": "ಈ ಆಯ್ಕೆ ಸರಿಯಿಲ್ಲ. ಮತ್ತೆ ಆರಿಸಿ.", "again": "ಕೇಳಿಸಲಿಲ್ಲ, ಮತ್ತೆ ಹೇಳಿ.",
           "server": "ನಿಮ್ಮ ಧ್ವನಿ ಬರಲಿಲ್ಲ. ಮತ್ತೆ ಹೇಳಿ."},
    "pa": {"thinking": "ਇੱਕ ਮਿੰਟ, ਮੈਂ ਵੇਖ ਰਿਹਾ ਹਾਂ।", "no_input": "ਤੁਹਾਡੀ ਆਵਾਜ਼ ਨਹੀਂ ਆਈ। ਫਿਰ ਬੋਲੋ।",
           "wrong": "ਇਹ ਵਿਕਲਪ ਸਹੀ ਨਹੀਂ ਹੈ। ਫਿਰ ਚੁਣੋ।", "again": "ਸੁਣਿਆ ਨਹੀਂ, ਫਿਰ ਬੋਲੋ।",
           "server": "ਤੁਹਾਡੀ ਆਵਾਜ਼ ਨਹੀਂ ਆਈ। ਫਿਰ ਬੋਲੋ।"},
    "ta": {"thinking": "ஒரு நிமிடம், பார்க்கிறேன்.", "no_input": "உங்கள் குரல் வரவில்லை. மீண்டும் சொல்லுங்கள்.",
           "wrong": "இந்த தேர்வு சரியில்லை. மீண்டும் தேர்வு செய்யுங்கள்.", "again": "கேட்கவில்லை, மீண்டும் சொல்லுங்கள்.",
           "server": "உங்கள் குரல் வரவில்லை. மீண்டும் சொல்லுங்கள்."},
    "te": {"thinking": "ఒక్క నిమిషం, చూస్తున్నాను.", "no_input": "మీ గొంతు వినిపించలేదు. మళ్ళీ చెప్పండి.",
           "wrong": "ఈ ఎంపిక సరైనది కాదు. మళ్ళీ ఎంచుకోండి.", "again": "వినిపించలేదు, మళ్ళీ చెప్పండి.",
           "server": "మీ గొంతు వినిపించలేదు. మళ్ళీ చెప్పండి."},
}


def lines(lang):
    return LINES.get(lang) or LINES["hi"]
