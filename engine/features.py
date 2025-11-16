import subprocess
import sqlite3
import struct
import time
import webbrowser
import playsound as playsound 
import eel 
import os
import pvporcupine
import pyaudio
import sqlite3
from urllib.parse import quote
import pyautogui
from engine.command import speak
from engine.config import ASSISTANT_NAME, LLM_KEY
from engine.helper import extract_yt_term, markdown_to_text, remove_words
import pywhatkit as kit



# Playing assistant sound function
con = sqlite3.connect('Jarvis.db')
cursor = con.cursor()

@eel.expose
# This function plays a sound file when called.
def playAssistantsound():
    
    music_dir = "www\\assets\\audio\\start_sound.mp3"
    
    playsound.playsound(music_dir)
    
@eel.expose
# This function plays a sound file when called.
def playclicksound():
    
    music_dir = "www\\assets\\audio\\click.mp3"
    
    playsound.playsound(music_dir)
    
def openCommand(query):
    query = query.replace(ASSISTANT_NAME, "")
    query = query.replace("open", "")
    query = query.lower()           # <-- यहाँ assign करें
    app_name = query.strip()
    
    if app_name != "":
        try:
            cursor.execute(
                "SELECT path FROM sys_commands WHERE name IN (?)", (app_name,))
            results = cursor.fetchall()
            
            if len(results) != 0:                
                speak("Opening " + app_name)
                os.startfile(results[0][0])
        
            else:
                cursor.execute(
                    "SELECT url FROM web_commands WHERE name IN (?)", (app_name,))
                results = cursor.fetchall()
                
                if len(results) != 0:
                    speak("Opening " + app_name)
                    webbrowser.open(results[0][0])
                else:
                    speak("Opening " + app_name)
                    try:
                        os.system("start " + app_name)
                    except:
                        speak("not found")
        except:
            speak("Something went wrong while opening the command.")
                
        
def PlayYoutube(query):
    search_term=extract_yt_term(query)
    speak("Playing " + search_term + " on YouTube")
    kit.playonyt(search_term)
    
def hotword():
    porcupine=None
    paud=None
    audio_stream=None
    try:
        
        # pre trained keyword
        porcupine = pvporcupine.create(keywords=["jarvis"])
        paud = pyaudio.PyAudio()
        audio_stream = paud.open(rate=porcupine.sample_rate,channels=1,format=pyaudio.paInt16,input=True,frames_per_buffer=porcupine.frame_length)
        
        # loop for streaming 
        while True:
            keyword = audio_stream.read(porcupine.frame_length)
            keyword = struct.unpack_from("h" * porcupine.frame_length, keyword)
            
            # processing keyword comes for mic
            keyword_index = porcupine.process(keyword)
            
            if keyword_index >= 0:
                print("Hotword Detected")
                
                #pressing shortcut key alt + j
                import pyautogui as autogui
                autogui.keyDown('alt')
                autogui.press('j')
                time.sleep(2)
                autogui.keyUp('alt')
    except:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
        if paud is not None:
            paud.terminate()
    finally:
        if porcupine is not None:
            porcupine.delete()
        if audio_stream is not None:
            audio_stream.close()
            
            
# find contacts
def findContact(qurey):
    word_to_remove = [ASSISTANT_NAME,"make", "a", "to", "phone", "call", "send", "message", "whatsapp"]
    qurey = remove_words(qurey, word_to_remove)
   
    try:
        
        qurey = qurey.strip().lower()
        cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + qurey + '%', qurey + '%'))
        results = cursor.fetchall()
        print(results[0][0])
        mobile_number_str = str(results[0][0])
        
        if not mobile_number_str.startswith("+91"):
            mobile_number_str = "+91" + mobile_number_str
            
        return mobile_number_str,qurey
    except:
        speak("Contact not found")
        return 0, 0
    
    
#whatsapp
def whatsApp(mobile_no, message, flag, name):
    if flag == "message":
        target_tab = 20
        Jarvis_message = "message send successsfully to " + name
    elif flag == "call":
        target_tab = 14 
        message = ""
        Jarvis_message = "Calling " + name
    else:
        target_tab = 13
        message = ""
        Jarvis_message = "starting video call with " + name


    # Encode the message for URL
    encoded_message = quote(message)

    # construct the URL
    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

    # construct the full command
    full_command = f'start "" "{whatsapp_url}"'

    # open WhatsApp with the constructed URL using cmd.exe
    subprocess.run(full_command, shell=True)
    time.sleep(5)
    subprocess.run(full_command, shell=True)

    for i in range(1, target_tab):
        pyautogui.hotkey("tab")
        time.sleep(0.1)

    pyautogui.hotkey("enter")
    speak(Jarvis_message)


    
#android automation
def makeCall(name, mobileNo):
    mobileNo = mobileNo.replace(" ", "")
    speak("Calling " + name)
    command='adb shell am start -a android.intent.action.CALL -d tel:' + mobileNo
    os.system(command)
    
# to send message
def sendMessage(message, mobileNo, name):
    from engine.helper import replace_spaces_with_percent_s, goback, keyEvent, tapEvents, adbInput  
    mobileNo = mobileNo.replace(" ", "")
    message = replace_spaces_with_percent_s(message)
    speak("Sending message to " + name)
    goback(4)
    time.sleep(1)
    keyEvent(3)
    # open sms app
    tapEvents(410, 2150)
    #start chat
    tapEvents(940, 2040)
    #tap on input
    tapEvents(620, 1315)
    #search mobile no
    adbInput(mobileNo)
    #tap on search
    tapEvents(400, 330)
    #input message
    adbInput(message)
    #tap on name
    tapEvents(500, 730)
    #send message
    tapEvents(990, 1310)
    speak("message send successfully to " + name)
    
import google.generativeai as genai
def gemini(query):
    try:
        query = query.replace(ASSISTANT_NAME, "")
        query = query.replace("search", "")
        # Set your API key
        genai.configure(api_key=LLM_KEY)
        
        # Select a model 
        model = genai.GenerativeModel("gemini-2.0-falsh")
        
        # Generate a response
        response = model.generate_content(query)
        filter_text = markdown_to_text(response.text)
        speak(filter_text)
    except Exception as e:
        print("Error:", e)