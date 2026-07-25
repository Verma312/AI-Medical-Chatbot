from langdetect import detect
import re # import regular expression 

def clean_text(text): # function to clean the text by removing special character
    return text.strip().lower() # rturn cleaned text

# ------------------------------------------
def detect_language(text):
    try:
        if not text or not text.strip():
            return "en"

        return detect(text)

    except:
        return "en"
# -----------------------------------
INTENTS =  { # dictionary of intents and their corresponding keywords
     "hi":  ["hi","hii","hiii","hy","hello","hey"],
     "who": ["kon ho", "tum kon ho","who are you"],
     "how " : ["kese ho", "how are how"],
     "thanks" :["thank you", "thanks", "shukriya", "dhanyawad"],
     "goodbye":["bye", "goodbye", "chalta hu", "alvida"],
    "fever": ["fever", "bukhar", "temperature", "hot body"],
    "cold": ["cold", "sardi", "naak", "running nose"],
    "cough": ["cough", "khansi", "khans"],
    "headache": ["headache", "head dard", "sar dard", "migraine"],
    "stomach_pain": ["stomach", "pet dard", "gas", "abdomen"],
    "vomiting": ["vomit", "ulti", "throw up", "nausea"],
    "weakness": ["weak", "kamzori", "thakan"]
}

# ---------------- Detect Intent ----------------
def detect_intent(text): # function to detect the intent of the user input based on keywords
    text = clean_text(text) # clean the text

    best_intent = "unknown" # unkown by default
    max_score = 0 # score to keep track

    for intent, keywords in INTENTS.items(): # loop through the intents and theirkeywords
        score = 0

        for kw in keywords:# loop through the keywords of each intent
            if kw in text: # if keyword is present in the text thren incriment score 1
                score += 1

        if score > max_score:
            max_score = score
            best_intent = intent

    return best_intent

# ---------------- Extract Keywords ----------------
def extract_keywords(text): # function to extraact keyword from the user input based stop words
    text = clean_text(text)
    words = text.split()

    stop_words = ["mujhe", "hai", "ho", "ho gaya", "the", "a", "an", "is"] # stop words to remove from user input

    keywords = [w for w in words if w not in stop_words] # list comprhension to remove stop words from user input

    return keywords # return the extract keywords