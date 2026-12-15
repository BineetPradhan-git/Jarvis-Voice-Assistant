import pyttsx3
import speech_recognition as sr
import os
import time
import webbrowser
from urllib.parse import quote_plus


def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate',150)
    engine.setProperty('volume',1)
    engine.say(text)
    engine.runAndWait()

mic = sr.Microphone()
recognizer = sr.Recognizer()
while True:
    with mic as source:
        print("Listening...")
        audio = recognizer.listen(source)
    print("Recognizing...")
    try:
        text = recognizer.recognize_google(audio)
        print("You said:",text)
    except sr.UnknownValueError:
        speak("Sorry, i cant understand your audio")
        continue
    except sr.RequestError:
        speak("Speech recognition is unavailable please connect to internet")
        continue
    
    command_found = False
    if "exit" in text.lower():
        speak("Goodbye see you")
        break
        command_found = True
    if "hello" in text.lower():
        speak("Hello, How are you")
        command_found = True
    if "open whatsapp" in text.lower():
        speak("Opening whatsapp")
        os.startfile("whatsapp:")
        command_found  =True
    if "open chrome" in text.lower():
        speak("Opening chrome")
        os.startfile("https://www.google.com")
        command_found = True
    if "current time" in text.lower():
        current_time = time.strftime("%I:%M%p")
        print(current_time)
        speak(f"The current time is {current_time}")
        command_found = True
    if "today's date" in text.lower():
        todays_date = time.strftime("%d-%B-%Y")
        print(todays_date)
        speak(f"Today's date is {todays_date}")
        command_found =True

    if "search" in text.lower() and "youtube" in text.lower():
        search = text.lower().replace("search","")
        search = search.replace(" in youtube","")
        encode_search = quote_plus(search)
        speak("Searching youtube for "+search)
        webbrowser.open("https://www.youtube.com/results?search_query=" + encode_search)
        command_found = True


     

    if not command_found :
        speak("Sorry i dont understand the command")
    
    



        