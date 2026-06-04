import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from groq import Groq

recognizer = sr.Recognizer()
engine = pyttsx3.init("sapi5")
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)


def speak(text):
    print("voxmind:", text)
    engine.say(text)
    engine.runAndWait()

def processAi(command):
    client = Groq(api_key="GROQ_API_KEY",
    )

    chat_completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":"you are a virtual assistant named jarvis skilled in general tasks like alexa and Google Cloud"},
        {"role": "user","content": command}
    ]
        
    )
    return chat_completion.choices[0].message.content
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = " ".join(c.lower().split(" ")[1:])
        link = musicLibrary.music[song]
        webbrowser.open(link)
    else:
        output = processAi(c)
        speak(output)
        
            

if __name__ == "__main__":
    speak("Initializing VOXMIND...")

    while True:
        r = sr.Recognizer()
        print("Recognizing...")

        try:
            with sr.Microphone() as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source)
                audio = r.listen(source, timeout=2, phrase_time_limit=1)

            word = recognizer.recognize_google(audio)
            print("You said:", word)
            
            if "vox" in word.lower():
                speak("yeah")

                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = r.listen(source)

                command = r.recognize_google(audio)
                print(command)
                processCommand(command)

        except Exception as e:
            print("Error: {0}".format(e))
            
            
            
            
            