import pyttsx3
import speech_recognition
import wikipedia
import pywhatkit
import webbrowser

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
        r.energy_threshold = 200
        audio = r.listen(source,phrase_time_limit=3)

    try:
        print("Understanding...")
        query = r.recognize_google(audio,language='en-in')
        print(f"you said {query} \n")

    except Exception as e:
        print("say that again")
        return "None"
    
    return query

# query = takeCommand().lower()

def GoogleSearch(query):
    if "google" in query:
        import wikipedia as googleScrap
    
        query = query.replace("jarvis","")
        query = query.replace("Google search","")
        query = query.replace("Google","")
        speak("this is what, I found.")

        try:
            pywhatkit.search(query)
            result = googleScrap.summary(query,1)
            speak(result)

        except:
            speak("I am sorry I did not find anything.")

def YoutubeSearch(query):
    if "youtube" in query:
        query = query.replace("jarvis","")
        query = query.replace("Search on youtube","")
        query = query.replace("Youtube","")
        web = "https://www.youtube.com/results?search_query=" + query
        webbrowser.open(web)
        pywhatkit.playonyt(query)
        speak("Done, sir")

def WikipediaSearch(query):
    if "wikipedia" in query:
        query = query.replace("jarvis","")
        query = query.replace("Search on wikipedia","")
        query = query.replace("wikipedia","")
        result = wikipedia.summary(query,sentences = 2)
        speak("Accoding to wikipedia.")
        print(result)
        speak(result)