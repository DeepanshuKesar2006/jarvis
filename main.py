import pyttsx3
import speech_recognition as sr
import webbrowser
import requests
import musiclibrary
from groq import Groq   

recognizer = sr.Recognizer()
engine = pyttsx3.init(driverName='nsss')  

engine.setProperty('rate', 170)
engine.setProperty('volume', 1)

client = Groq(api_key="API_KEY_HERE")  # Replace with your actual Groq API key

newsapi = "NEWS_API_KEY_HERE"  # Replace with your actual News API key

def speak(text):
    try:
        print("Jarvis:", text)
        engine.stop()
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print("Speech Error:", e)

def ask_ai(prompt):
    try:
        response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        print("AI Error:", e)
        return "Sorry, I am unable to process that right now."

def processcommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")
        speak("Opening Facebook")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
        speak("Opening LinkedIn")

    elif c.startswith("play"):
        try:
            song = c.replace("play", "").strip()
            link = musiclibrary.music.get(song)

            if link:
                webbrowser.open(link)
                speak(f"Playing {song}")
            else:
                speak("Song not found in library")

        except Exception as e:
            speak("Error playing song")

    elif "news" in c:
        speak("Fetching latest news...")

        try:
            url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
            r = requests.get(url)

            if r.status_code == 200:
                data = r.json()
                articles = data.get('articles', [])

                if not articles:
                    speak("No news found")
                    return

                for article in articles[:5]:
                    speak(article['title'])
            else:
                speak("Failed to fetch news")

        except Exception as e:
            print(e)
            speak("Error fetching news")

    else:
        
        reply = ask_ai(c)
        speak(reply)

if __name__ == "__main__":
    speak("Initializing Jarvis...")

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=5)

            word = recognizer.recognize_google(audio)

            if "jarvis" in word.lower():
                speak("Yes sir")

                with sr.Microphone() as source:
                    print("Jarvis active...")
                    audio = recognizer.listen(source, timeout=5)

                command = recognizer.recognize_google(audio)
                print("Command:", command)

                processcommand(command)

        except sr.UnknownValueError:
            print("Could not understand")

        except sr.WaitTimeoutError:
            print("Listening timeout")

        except Exception as e:
            print("Error:", e)