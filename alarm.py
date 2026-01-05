import pyttsx3
import speech_recognition
import datetime
import os

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate",170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


extractedtime = open("alarmtxt.txt","rt")
time = extractedtime.read()
time = str(time)
extractedtime.close()

deletetime = open("alarmtxt.txt","r+")
deletetime.truncate()
deletetime.close()

def ring(time):
    settime = str(time)
    timenow = settime.replace("jarvis","")
    timenow = timenow.replace("set alarm","")
    timenow = timenow.replace(" and ",":")
    alarmtime = str(timenow)
    print(alarmtime)
    while True:
        currenttime = datetime.datetime.now().strftime("%H:%M:%S")
        if currenttime == alarmtime :
            speak("Alarm rining,sir")
            os.startfile("ring.mp3")
        elif currenttime + "00:00:30" == alarmtime :
            exit()

ring(time)