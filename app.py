import streamlit as st # import streamlit library for web app
import database as db # databade file import
import nlp_engine as nlp # nlp engline file import
import translator as translator # translator file import
from langdetect import detect
import time # import time library for time related function
import voice # voice file import
import doc_reader # doc_reader file import
from knowledge_base import qa_data # user query file import from knowledge base file
from feedback import show_feedback
from streamlit_autorefresh import st_autorefresh


st.set_page_config(
    page_title="HealthBot",
    page_icon="🩺"
)
#################initialize session############################
if "current_session" not in st.session_state:#any session is not active by defautl so create new session
    st.session_state.current_session = str(time.time())
if "messages" not in st.session_state:
    st.session_state.messages = []
if "show_feedback" not in st.session_state:
    st.session_state.show_feedback = False
if "text_to_speak" not in st.session_state:
 st.session_state.text_to_speak = None
if "last_activity_time" not in st.session_state:
    st.session_state.last_activity_time = time.time() # when page is load then current time will be load
if "is_speaking" not in st.session_state:
     st.session_state.is_speaking = False

#------------------ Sidebar Logic------------------------------------------------------

st.sidebar.title(" Chat History")
if st.sidebar.button(" New Chat"):
    st.session_state.current_session = str(time.time()) # new uniq id 
    st.session_state.messages = [] # start new chat so empty message list
    st.session_state.show_feedback = False
    if "feedback_submitted" in st.session_state:
     st.session_state.feedback_submitted = False
     st.session_state.last_activity_time = time.time()
    st.rerun()
st.sidebar.write("---") # seprator line in sidebar
history_sessions = db.get_all_sessions() # history session from database
for sess_id, title in history_sessions: # iterate through all old chat session and show in sidebar
    if st.sidebar.button(f"📁 {title}", key=sess_id):# button for all old chats
        st.session_state.current_session = sess_id
        st.session_state.messages = db.get_session_messages(sess_id)# load chats message from databse
        st.session_state.show_feedback = False
        st.session_state.last_activity_time = time.time()
        if "feedback_submitted" in st.session_state:
         st.session_state.feedback_submitted = False
         st.session_state.text_to_speak = None
         st.rerun()
##-------------------------------MAIN INTERFAC------------------------------------#### #title or heading
st.title("🩺 AI-Driven Public Health Chatbot")  # page pe heading show krne ke liye
st.write("Ask questions about health, symptoms and diseases.")  # for guide user 
st_autorefresh(interval=300000, key="timeout_counter") #in every 10 second check in background
current_time = time.time()
time_difference = current_time - st.session_state.get("last_activity_time", current_time)#check 1 minute is complete from last activity
if time_difference >= 300 and not st.session_state.is_speaking:
   boot_followup = "I hope your concerned is resolved.Do you need any other help? Please mention yes or no "
   if not st.session_state.messages or st.session_state.messages[-1]["content"] != boot_followup:
    st.session_state.messages.append({"role": "assistant", "content": boot_followup})
    db.save_chat_message(st.session_state.current_session, role="assistant", content=boot_followup)      
    with st.chat_message("assistant"):
            st.write(boot_followup) 
    try:# trigger voice input without any repetation
      clean_followup = boot_followup.replace("\n", " ").strip()
      voice.bot_speak(clean_followup, lang="user_lang")
    except Exception as e: 
      st.error(e)
    st.session_state.last_activity_time = time.time()
    st.rerun()
#----#show message on screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])
#---------input----------- # app.py meri main file hai jisme user ke action handel hote hai or usi according response genrate hota hai
voice_text = voice.get_voice_input() # voice input function call from voice.py file and return text
user_input = st.chat_input("Write your health problem....")
if voice_text:
    user_input = voice_text

final_reply = ""
user_lang = "en"
intent = "unknown"
english_input = ""
show_feedback_for_this_reply = False

if user_input:
    user_lang = nlp.detect_language(user_input)
    st.session_state.last_activity_time = time.time()  
    st.session_state.feedback_submitted = False
    st.session_state.show_feedback = False

    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append({"chat_title": "Health ChatBot", "role": "user", "content": user_input})

    chat_title = " ".join(user_input.split()[:5]) + "..."
    db.save_chat_message( 
        st.session_state.current_session,title= "Health ChatBot",role="user",content=user_input
    )
    with st.spinner("Thinking..."):

################ user disease query############################################
      user_input = user_input.lower()

      if user_input in qa_data:
        final_reply = qa_data[user_input]

      elif "stomach pain" in user_input or "pet dard" in user_input or "pet me dard" in     user_input:
       final_reply = " Where is pain located ?\n\n1.upper abdomen\n2. lower abdomen\n3. around the belly button?"
      elif user_input == "upper abdomen":
       final_reply = "Is there gas?(yes/no)"
      elif  user_input == "yes":
        final_reply = """Here are some tips to relieve gas and bloating at home:
 1. Instant Home Remedies
Warm Water: Drink a glass of lukewarm water. It helps soothe the digestive tract and moves the gas along.

Asafoetida (Hing): Mix a pinch of hing in warm water and drink it, or mix it with a few drops of water to make a paste and apply it around your belly button.

Ginger or Mint Tea: Chew on a small piece of fresh ginger or drink warm ginger/peppermint tea. They are excellent for releasing trapped gas.

Fennel Seeds (Saunf): Chew a teaspoon of fennel seeds. They contain oils that reducebloating and gas.

2. Physical Movements
Walking: A short 10-15 minute walk can help move the trapped gas through your digestive system.

Gas-Relieving Yoga Pose (Pawanmuktasana): Lie on your back, bring your knees up to your chest, and hug them tightly. Hold this position for a few minutes to help release the pressure.

3. Quick Dietary Adjustments
Avoid carbonated drinks (soda, cold drinks) and chewing gum, as they introduce more air into your stomach.

Avoid lying down immediately after eating or drinking water.
 show_feedback_for_this_reply = True

⚠️ When to see a doctor: If your gas pain is accompanied by severe vomiting, fever, weight loss, or blood in your stool, please consult a healthcare professional immediately."""
      elif user_input == "no":
       final_reply = """ Upper abdominal  pain can be caused by various condition such as gastritis, peptic ulcers, gallstones, or liver problem.It is imoprtant to consult a healthcare professional for proper diagnosis and treatment. In the meantime,you can try to avoid spicy and fatty foods, eat smaller meals, and stay hydrated. If the pain is severe or persistent, seek medical attention immediately."""
       show_feedback_for_this_reply = True

      elif user_input == "lower abdomen":
        final_reply = """Lower abdominal pain can be caused by various conditions such as urinary tract infections, constipation, irritable bowel syndrome, or gynecological issues."""
        show_feedback_for_this_reply = True

      elif user_input == "around the belly button":
       final_reply = """ Pain around the belly button can be caused by various conditions such as appendicitis, hernia, or gastrointestinal issues. It is important to consult a healthcare professional for proper diagnosis and treatment. In the meantime, you can try to avoid heavy meals, stay hydrated, and monitor your symptoms. """
       show_feedback_for_this_reply = True

################## NLP #################################################
      else:
        try:
            user_lang = nlp.detect_language(user_input)
        except:
            user_lang = 'en'
        try:
              english_input = translator.translate_to_english(user_input)
              print("Original:", user_input)
              print("English:", english_input)
        except:
             english_input = user_input
        try:
           intent = nlp.detect_intent(english_input)
        except:
            intent = "unknown"
################## disease search########################################
        disease_data = doc_reader.get_disease_info(english_input)#doc file search 
        if disease_data:
          response = ""
          if "Disease" in disease_data:
           response += f"🩺 Disease\n{disease_data['Disease']}\n\n"

          if "Description" in disease_data:
            response += f"📝 Description\n{disease_data['Description']}\n"

          if "Symptoms" in disease_data:
            response += f"\n🤒 Symptoms\n{disease_data['Symptoms']}\n"

          if "Causes" in disease_data:
           response += f"\n⚠️ Causes\n{disease_data['Causes']}\n"

          if "Home Care" in disease_data:
            response += f"\n🏠 Home Care\n{disease_data['Home Care']}\n"

          if "Treatment" in disease_data:
           response += f"\n💊 Treatment\n{disease_data['Treatment']}\n"
          if "Prevention" in disease_data:
            response += f"\n🛡 Prevention\n{disease_data['Prevention']}\n"
          if "When to Consult a Doctor" in disease_data:
           response += f"\n👨‍⚕️ When to Consult a Doctor\n{disease_data['When to Consult a Doctor']}\n"

          if "Emergency Symptoms" in disease_data:
           response += f"\n🚨 Emergency Symptoms\n{disease_data['Emergency Symptoms']}\n"

          if "Disclaimer" in disease_data:
           response += f"\n⚠️ Disclaimer\n{disease_data['Disclaimer']}\n"

           db.save_nlp_results(english_input, response)
           final_reply = translator.translate_to_user_language(response, user_lang)
           show_feedback_for_this_reply = True
        
        else:
          if intent ==  "hi" or user_input in ["hy" in user_input or "hii" in user_input or "hey"in user_input or "hiii" in user_input or "hello" in user_input]:
             final_reply ="Hello! How can I help you today?"
             show_feedback_for_this_reply = False
          elif intent =="who" or user_input in  ["kaun ho" in user_input or "who are you" in user_input]:
             final_reply = "I am HealthBot, an AI-driven public health chatbot. I can help you understand symptoms and suggest home remedies."
             show_feedback_for_this_reply = False
          elif intent =="how" or user_input in ["how are you" in user_input or "kaise ho" in user_input]:
             final_reply = "I'm doing great, thank you for asking! I'm ready to help you with your health concerns. What symptoms are you experiencing?"
             show_feedback_for_this_reply = False
          elif intent == "thanks" or user_input in ["thank you", "thanks", "shukriya", "dhanyawad"]:
             final_reply = "You're welcome! Take care of your health. Let me know if you need anything else."
             show_feedback_for_this_reply = True 
          elif intent == "goodbye" or user_input in ["bye", "goodbye", "chalta hu", "alvida"]:
             final_reply = "Goodbye! Stay healthy and safe. Consult a doctor if your symptoms worsen."
             show_feedback_for_this_reply = False

          elif intent == "fever" or intent == "bukhar" or intent == "temprature" or intent == "hot body":
             final_reply = """If you have a fever, make sure to get plenty of rest, drink plenty of fluids, and monitor your temperature. You may take a fever-reducing medicine such as paracetamol if appropriate. If your fever is very high, lasts for more than 2-3 days, or is accompanied by severe symptoms like difficulty breathing, confusion, persistent vomiting, or severe pain, please consult a healthcare professional immediately."""
             show_feedback_for_this_reply = True

          elif intent == "cold" or intent == "sardi":
                final_reply = """You may have a common cold. Get adequate rest, drink plenty of warm fluids, and eat nutritious food. If your symptoms last more than a few days, become severe, or you develop a high fever or difficulty breathing, consult a doctor."""          
                show_feedback_for_this_reply = True

          elif intent == "headache":
               final_reply = """If you have a headache, get some rest, drink plenty of water, and avoid stress or loud noises. If needed, you may take a pain reliever such as paracetamol, following the recommended dosage. If the headache is severe, lasts for a long time, keeps coming back, or is accompanied by symptoms such as fever, vomiting, confusion, vision changes, weakness, or difficulty speaking, seek medical attention immediately."""
               show_feedback_for_this_reply = True


          elif intent == "cough":
             final_reply = """If you have a cough, stay hydrated by drinking plenty of fluids, get enough rest, and avoid smoking or other irritants. Warm drinks or honey (for people over 1 year old) may help soothe the throat. If the cough lasts for more than 2-3 weeks, is severe, or is accompanied by high fever, difficulty breathing, chest pain, or coughing up blood, seek medical attention immediately.."""
             show_feedback_for_this_reply = True

          else:
              final_reply = "I couldn't understand your issue. Please describe your symptoms in more detail."

#Output Block
if final_reply:
    final_reply = translator.translate_to_user_language(final_reply, user_lang)
    st.session_state.show_feedback = show_feedback_for_this_reply
    st.session_state.messages.append({
        "role": "assistant","content": final_reply
    })
    # Agar aapke function me parameter order (session_id, role, content) hai toh explicit naam de kar save karein:
    with st.chat_message("assistant"):
     st.write(final_reply)
    db.save_chat_message(
     session_id=st.session_state.current_session, 
     role="assistant", 
      title="Health Chat",
    content=final_reply
)
    try:
      clean_speech = (
      final_reply
     .replace("🩺", "")
     .replace("📝", "")
     .replace("🤒", "")
     .replace("⚠️", "")
     .replace("💊", "")
     .replace("🛡", "")
     .replace("🚨", "")
     .replace("\n", " ")
     .replace("*", "")
     .replace("-", " ")
     .strip()
)
      st.session_state.is_speaking = True      
      voice.bot_speak(clean_speech, lang="en")
      st.session_state.is_speaking = False
    except Exception as e:
     pass
    if st.session_state.get("show_feedback",False):    # Show feedback after assistant reply
     show_feedback()

    