import pyttsx3
import speech_recognition
from bs4 import BeautifulSoup
import requests
import datetime
import os

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def takeCommand():
    r = speech_recognition.Recognizer()
    with speech_recognition.Microphone() as source:
        print("lisning...")
        r.pause_threshold = 1 
        r.energy_threshold = 150
        audio = r.listen(source,phrase_time_limit=3)

    try:
        print("Understanding...")
        query = r.recognize_google(audio,language='en-in')
        print(f"you said {query} \n")

    except Exception as e:
        print("say that again")
        return "None"
    
    return query

def alarm(query):
    timehere = open("alarmtxt.txt", "a")
    timehere.write(query)
    timehere.close()
    os.startfile("alarm.py")



if __name__ == "__main__":
    while True:
        query = takeCommand().lower()
        if "hey jarvis" in query:
            from GreetMe import greetMe
            greetMe()

            while True:
                query = takeCommand().lower()
                if "go to sleep" in query:
                    speak("ok sir, you can call me anytime.")
                    break

                elif "hello" in query:
                    speak("Hello sir,How are you?")
                elif "thank you" in query:
                    speak("You are welcome.")
                elif "how are you." in query:
                    speak("I am parfact")
                elif "i am fine" in query:
                    speak("Good to hear it.")
                elif "open" in query or "launching" in query:
                    from openapp import openweb
                    openweb(query)
                
                elif "close" in query:
                    from openapp import close
                    close(query)

                elif "set alarm" in query:
                    print("input time exp:- 10 and 10 and 10")
                    speak("Set the time.")
                    a = input("Enter you are time :-")
                    alarm(a)
                    speak("alarm set, sir")

                elif "google" in query:
                    from SearchInfo import GoogleSearch
                    GoogleSearch(query)
                elif "youtube" in query:
                    from SearchInfo import YoutubeSearch
                    YoutubeSearch(query)
                elif "wikipedia" in query:
                    from SearchInfo import WikipediaSearch
                    WikipediaSearch(query)
                elif "weather" in query:
                    scarch = "temperature in Mumbai"
                    url = f"https://www.google.com/search?q={scarch}"
                    r = requests.get(url)
                    data = BeautifulSoup(r.text,"html.parser")
                    tamp = data.find("div", class_ = "BNeawe").text
                    speak(f"current{scarch} is {tamp}")
                elif "temperature" in query:
                    scarch = "temeprature in Mumbai"
                    url = f"https://www.google.com/search?q={scarch}"
                    r = requests.get(url)
                    data = BeautifulSoup(r.text,"html.parser")
                    tamp = data.find("div", class_ = "BNeawe").text
                    speak(f"current{scarch} is {tamp}")
                
                elif "the time" in query:
                    time = datetime.datetime.now().strftime("%H:%M")
                    speak(f"Sir, the time is now{time}")
                elif "now sleep" in query:
                    speak("OK now, I am going to sleep.")
                    exit()