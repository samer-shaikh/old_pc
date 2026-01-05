import os
import pyttsx3
import webbrowser
import pyautogui
from time import sleep

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

dicoapp = {"commandprompt":"cmd","excel":"excel","word":"winword","vscode":"code"}

def openweb(query):
    if ".com" in query or ".co.in" in query or ".in" in query or ".org" in query:
        speak("Launching, sir")
        query = query.replace("jarvis","")
        query = query.replace("launching","")
        query = query.replace("open","")
        query = query.replace(" ","")
        webbrowser.open(f"https://www.{query}")
    else:
        keys = list(dicoapp.keys())
        for app in keys:
            if app in query:
                os.system(f"start {dicoapp[app]}")

def close(query):
    if "one tab" in query or "1 tab" in query:
        pyautogui.hotkey("ctrl","w")
    elif "two tab" in query or "2 tab" in query:
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        speak("All tabs are closed.")
    else:
        keys = list(dicoapp.keys())
        for app in keys:
            if app in query:
                os.system(f"taskkill /f /im {dicoapp[app]}.exe")



