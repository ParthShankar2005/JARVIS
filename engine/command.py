import pyttsx3
import speech_recognition as sr
import eel
import time
# Example usage of pyttsx3 to make the assistant speak
def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices') 
    engine.setProperty('voice', voices[0].id) 
    engine.setProperty('rate', 174) 
    eel.DisplayMessage(text)
    engine.say(text)
    eel.receiverText(text)
    engine.runAndWait()

@eel.expose
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print('Listening...')
        eel.DisplayMessage('Listening...')
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, 15,10)
    
    try:
        print('Recognizing...')
        eel.DisplayMessage('Recognizing...')
        query = r.recognize_google(audio, language='en-in')
        print(f"Professor: {query}")
        eel.DisplayMessage(query)
        time.sleep(3)
        
    except Exception as e:
        
        return ""
    
    return query.lower()
 # Example text to be spoken by the assistant
 
@eel.expose

def allCommands(message=1):
    
    if message == 1:
        query=takecommand()
        print(query)
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)
    try:
                
        if "open" in query:
            from engine.features import openCommand
            openCommand(query)
            
        elif "on youtube" in query:
            from engine.features import PlayYoutube
            PlayYoutube(query)
            
        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp, makeCall, sendMessage 
            contact_no, name = findContact(query)
            if (contact_no != 0):
                speak("Which mode you want to use whatsapp or mobile")
                preferance = takecommand()
                print(preferance)
                
                if "mobile" in preferance:
                    if "send message" in query or "send sms" in query:
                        speak("What do you want to send?")
                        message = takecommand()
                        sendMessage(contact_no, message, name)
                    elif "phone call" in query:
                        makeCall(name, contact_no)
                    else:
                        speak("please try again")
                elif "whatsapp" in preferance:
                    message = "message"
                    if "send message" in query:
                        speak("What do you want to send?")
                        message = takecommand()
                    elif "phone call" in query:
                        message = 'call'
                    else: 
                        message = 'video call'
                        
                    whatsApp(contact_no, query, name)
        
        else:
            from engine.features import genai
            genai(query)    
            
    except:
        print("Error in executing command")
        
    eel.ShowHood()
