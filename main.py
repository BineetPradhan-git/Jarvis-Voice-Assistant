import pyttsx3
import speech_recognition as sr
import os
import time
import webbrowser
from urllib.parse import quote_plus
import pyautogui

print("Say 'exit' to stop.")
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate',150)
    engine.setProperty("volume",1)
    engine.say(text.lower())
    engine.runAndWait()

recognizer = sr.Recognizer()
mic = sr.Microphone()
while True:
    with mic as source:
        print("Listening...")
        audio = recognizer.listen(source)
    print("Recognizing...")
    try:
        text = recognizer.recognize_google(audio)
        print("You said:",text)
    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand")
        continue
    except sr.RequestError:
        speak("Internet connection problem")
        continue

    command_found = False
    if "exit" in text.lower():
        speak("Goodbye!")
        break
    if "hello" in text.lower():
        speak("Hello! How are you")
        command_found = True
    if "good morning" in text.lower():
        speak ("Good morning dear. have a nice day")
        command_found = True
    if "good afternoon" in text.lower():
        speak ("Good afternoon dear. how is your day going")
        command_found = True
    if "good evening" in text.lower():
        speak ("Good evening buddy")
        command_found = True
    if "good night" in text.lower():
        speak("Good night, sweet dreams")
        command_found = True
    if "what is my name" in text.lower():
        speak("Your name is binit pradhan")
        command_found = True

    if "open whatsapp" in text.lower():
        speak("Opening Whatsapp")
        os.startfile("whatsapp:")
        command_found = True
    if "open notepad" in text.lower():
        speak("Opening notepad")
        os.startfile("notepad.exe")
        command_found = True
    if "open calculator" in text.lower():
        speak("Opening calculator")
        os.startfile("calc.exe")
        command_found = True  
    if "open chrome" in text.lower():
        speak("Opening chrome browser")
        os.startfile("chrome.exe") 
        command_found = True
    if "open chat" in text.lower():
        speak("Opening chatgpt")
        os.startfile("chatGPT:") 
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
    if "what day is it" in text.lower():
        todays_day = time.strftime("%A")
        print(todays_day)
        speak(f"Today is {todays_day}")
        command_found = True
    if 'open google' in text.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        command_found = True
    if 'open youtube' in text.lower():
        speak("Opening Youtube")
        webbrowser.open("https://www.youtube.com")
        command_found = True
    if "search" in text.lower() and "youtube" in text.lower():
        search = text.lower().replace("search ","")
        search = search.replace(" in youtube","")
        encode_search = quote_plus(search)
        speak("Searching Youtube for "+search)
        webbrowser.open("https://www.youtube.com/results?search_query="+encode_search)
        command_found = True
    if "search" in text.lower() and "google" in text.lower():
        search = text.lower().replace("search ","")
        search = search.replace(" in google","")
        encode_search = quote_plus(search)
        # print(encode_search)
        speak("Searching google for "+search)
        webbrowser.open("https://www.google.com/search?q="+encode_search)
        command_found = True

    if "send whatsapp message" in text.lower():
        command_found = True
        speak("Opening whatsapp")
        os.startfile("whatsapp:")
        time.sleep(1)
        contact = text.lower().replace("send whatsapp message to ","") 
        contact = contact.strip()

        if contact == "ma":
            contact = "maa"
        if contact == "Sue" :
            contact = "SU"
       
        speak(f"Searching {contact}")
        pyautogui.click(1244, 155)
        pyautogui.hotkey("ctrl","a")
        pyautogui.write(contact, interval=0.1)
        time.sleep(0.1)
        pyautogui.click(1274, 351)
        time.sleep(1)
        speak("What message should I send?")
        with mic as source:
            print("Listening for message...")
            audio = recognizer.listen(source)
        
        message = recognizer.recognize_google(audio)
        
        print("Message:",message)
        pyautogui.click(1319,959)
        pyautogui.write(message,interval=0.05)


        # time.sleep(5)
        # print(pyautogui.position())




    if not command_found:
        speak("Sorry, I don't understand that command")











