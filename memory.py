import pyttsx3
import speech_recognition as sr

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
        speak("Sorry, I couldnot understand")
    except sr.RequestError:
        speak("Low internet connecticity")

if 

        
