import speech_recognition as r_module # impoer for voice input
import os # import for 
import streamlit as st # import for web platform
from gtts import gTTS # import for text to speech


def get_voice_input(): # function of voice input
    # it is show small mic icon button and convert voice into text
    if st.button("🎙️"): # mic button is clicked
        try:
           recognizer = r_module.Recognizer()
           with r_module.Microphone() as source:
             st.info("Ready!Please say ...")
             recognizer.adjust_for_ambient_noise(source, duration=1)

             audio_data = recognizer.listen(source, timeout=5, phrase_time_limit=10)
           st.success("🔄 Voice recorded| Processing...")
            # put language hi-IN it identify hindi/english both language
           text = recognizer.recognize_google(audio_data, language='hi-IN')
           return text
    
        except r_module.UnknownValueError:
           st.toast("**Your voice is not clear! speak again।**") # small popop message
        except r_module.RequestError:
             st.error("Internet connection is slow! Try again later")
        except Exception as e:
            st.error(f"Error: {e}")
            
    return None
def bot_speak(text, lang='en'): # function of covert bot response in voice
    #function of convert bot response in voicce

    try: # try to convert text into voice and play it on screen
        if not text.strip():
            return
        
        tts = gTTS(text=text, lang=lang, slow=False)#convert text into voice
        file_name = "response.mp3"
        tts.save(file_name)
        
        with open(file_name, "rb") as audio_file: 
            audio_bytes = audio_file.read() # read the audio file
            print(len(audio_bytes))
            st.audio(audio_bytes, format="audio/mp3", autoplay=True)
            
          #delete temparory file
        #os.remove(file_name) # delete the trmp audio file after playing it
    except Exception as e:
     st.error(f"Voice Error: {e}")
     print("Voice Error:", e)
    pass

    