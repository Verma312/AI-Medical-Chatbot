from langdetect import detect
from deep_translator import GoogleTranslator 
from deep_translator.exceptions import LanguageNotSupportedException 


# ---------------- TRANSLATE TO ENGLISH ----------------
def translate_to_english(text):
    try:
        if not text or not text.strip():
            return ""

        return GoogleTranslator(source='auto', target='en').translate(text)

    except Exception as e:
        print("Translate to English Error:", e)
        return text


# ---------------- TRANSLATE TO USER LANGUAGE ----------------
def translate_to_user_language(text, target_lang):
    try:
        if not text or not text.strip() or target_lang == 'en':
            return text

        return GoogleTranslator(source='en', target=target_lang).translate(text)

    except Exception as e:
        print("Translate to User Language Error:", e)
        return text


# ---------------- LANGUAGE DETECTION (FIXED) ----------------
def detect_language(text):
    try:
        if not text or not text.strip():
            return "en"

        return detect(text)

    except Exception as e:
        print("Detect Language Error:", e)
        return "en"