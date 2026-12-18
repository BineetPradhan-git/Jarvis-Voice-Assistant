import pyttsx3
import speech_recognition as sr
import os

engine = pyttsx3.init()
def speak(text):
    engine.setProperty("Rate",150)
    engine.setProperty("volume",1)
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
        print("Sorry, I couldnot understand")
        speak("Sorry, I couldnot understand")
        continue
    except sr.RequestError:
        print("Low internet connecticity")
        speak("Low internet connecticity")
        continue

    command_found = False
    if "exit" in text.lower():
        print("Exit command detected")
        speak("Goodbye!")
        engine.runAndWait()
        break
    if "hello" in text.lower():
        speak("Hello I am your JARVIS assistant.")
        command_found = True
    if "calculator" in text.lower():
        speak("Opening calculator")
        os.startfile("calc.exe")
        command_found = True

    if not command_found:
        print("No command matched!")
        speak("Sorry I don't understand that command")

        
