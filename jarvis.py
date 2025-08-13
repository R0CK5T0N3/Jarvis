import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import urllib.parse
import time


engine = pyttsx3.init()
engine.setProperty("rate", 170)  


def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


def wish_user():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am Jarvis. How can I help you today?")


def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=5)
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print("You said:", query)
        except Exception as e:
            print("Error:", e)
            return "none"
    return query.lower()


def search_song_on_spotify(song_name):
    query = urllib.parse.quote(song_name)
    url = f"https://open.spotify.com/search/{query}"
    speak(f"Searching {song_name} on Spotify.")
    webbrowser.open(url)


def run_jarvis():
    wish_user()
    time.sleep(2)

    while True:
        query = take_command()

        if query == "none":
            continue

        if 'wikipedia' in query:
            speak("Searching Wikipedia...")
            try:
                result = wikipedia.summary(query.replace("wikipedia", ""), sentences=2)
                speak("According to Wikipedia")
                speak(result)
            except:
                speak("Sorry, I couldn't find anything on Wikipedia.")

        elif 'open youtube' in query:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube.")

        elif 'open google' in query:
            webbrowser.open("https://www.google.com")
            speak("Opening Google.")

        elif 'what time is it' in query or 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        elif 'play' in query and 'on spotify' in query:
            song_name = query.replace("play", "").replace("on spotify", "").strip()
            if song_name:
                search_song_on_spotify(song_name)
            else:
                speak("Please say the name of the song.")

        elif 'stop' in query or 'exit' in query or 'quit' in query:
            speak("Goodbye! Have a great day.")
            break

        else:
            speak("Sorry, I didn’t understand that.")


if __name__ == "__main__":
    run_jarvis()
