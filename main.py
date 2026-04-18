import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import requests
import music_lib
import random
from openai import OpenAI
from config import NEWSAPI_KEY, OPENAI_API_KEY
recognizer = sr.Recognizer()


def aiprocess(txt):
    client = OpenAI(
    api_key=OPENAI_API_KEY
    )

    response = client.responses.create(
        model="gpt-5-nano",
        input=txt,
        store=True,
    )
    return response.output_text;



def speak(text):
    print("Speaking:", text)
    engine = pyttsx3.init('sapi5')  
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)


def process_command(c):
    c = c.lower()
    if "open google" in c:
        webbrowser.open("https://www.google.com")
        speak("Opening Google") 
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
        speak("opening youtube")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
        speak("opening linkedin")
    elif "music" in c:
        song=random.choice(list(music_lib.music.keys()))
        link=music_lib.music[song]
        webbrowser.open(link)
    elif "news" in c:
        print("Fetching news...")
        try:
            re = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWSAPI_KEY}")
            print("Status code:", re.status_code)
            data = re.json()
            print("Response:", data)
            if re.status_code == 200:
                articles = data.get("articles", [])
                if not articles:
                    speak("No news articles found")
                else:
                    speak(f"Here are the top {len(articles)} headlines")
                    for article in articles[:5]:  # only read 5 headlines
                        speak(article['title'])
            else:
                speak("Could not fetch news")
                print("Error:", data.get("message", "Unknown error"))
        except Exception as e:
            speak("News fetch failed")
            print("Exception:", e)
    else:
        output=aiprocess(c)
        print(output)
        speak(output)


if __name__ == "__main__":
    speak("hello my i help you")  
    r = sr.Recognizer()
    while True:
        
        print("recognizing...")
        try:
            with sr.Microphone() as source:
                print("Listening.....")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source,timeout=5,phrase_time_limit=3)
            word =r.recognize_google(audio)
            print("Heard:", word)
            if "jarvis" in word.lower():
                speak("yes") 
                time.sleep(1)
                with sr.Microphone() as source:
                    print("ready for command Listining...")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source,timeout=6,phrase_time_limit=6)
                command = r.recognize_google(audio)
                process_command(command)
            elif "exit" in word.lower():
                speak("Goodbye")
                break
            print(word)
        except sr.WaitTimeoutError:
             print("No speech detected, try again")
        except sr.UnknownValueError:
            print("audiao not found")