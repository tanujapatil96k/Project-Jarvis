import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import pyautogui
import time
# import os

recognizer = sr.Recognizer()
newsapi = "098296e07ec04f36a3c64a6a1d2b3810"

# engine = pyttsx3.init()


# def speak(text):
#     engine.say(text)
#     engine.runAndWait()
#     print("Speaking:", text)

def speak(text):
    print("Speaking:", text)

    engine = pyttsx3.init()
    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)

    engine.say(text)
    engine.runAndWait()

    engine.stop()

def processCommand(c):
    c = c.lower()

    if "open google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open facebook" in c:
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open linkedin" in c:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
        
    elif "open chatgpt" in c.lower():
        speak("Opening ChatGPT")
        webbrowser.open("https://chatgpt.com")
        
    elif "open whatsapp" in c:
        speak("Opening Whatsapp")
        pyautogui.press("win")
        # time.sleep(1)
        pyautogui.write("WhatsApp")
        pyautogui.press("enter")
        
    elif "close google" in c:
        speak("Closing Google")
        pyautogui.hotkey("ctrl", "w")

    elif "close facebook" in c:
        speak("Closing Facebook")
        pyautogui.hotkey("ctrl", "w")

    elif "close youtube" in c:
        speak("Closing YouTube")
        pyautogui.hotkey("ctrl", "w")

    elif "close linkedin" in c:
        speak("Closing LinkedIn")
        pyautogui.hotkey("ctrl", "w")

    elif "close chatgpt" in c:
        speak("Closing ChatGPT")
        pyautogui.hotkey("ctrl", "w")
        
    elif "close whatsapp" in c:
        speak("Closing WhatsApp")
        pyautogui.hotkey("alt", "f4")
        
    elif "close song" in c:
        speak("Closing song")
        pyautogui.hotkey("ctrl", "w")
        
        
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]

        if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
            speak(f"Playing {song}")
        else:
            speak("Sorry, this song is not in my music library.")
    
    
    elif "news" in c:
        r = requests.get(
        f"https://newsapi.org/v2/top-headlines?"
        f"country=in&"
        f"language=en&"
        f"pageSize=5&"
        f"apiKey={newsapi}"
    )


    if r.status_code == 200:
        data = r.json()
        articles = data.get("articles", [])

        for article in articles:
            speak(article["title"])
        
    else:
        speak("Sorry, I don't understand that command.")


if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:

        r = sr.Recognizer()
        
        try:
            # Listen for wake word
            with sr.Microphone() as source:
                print("Listening for Jarvis...")
                audio = r.listen(
                    source,
                    timeout=3,
                    phrase_time_limit=3
                )

                word = r.recognize_google(audio)

                print("You said:", word)

                if "jarvis" in word.lower():

                    print("Jarvis detected!")
                    speak("Ya")

                    # Listen for command
                    with sr.Microphone() as source:

                        print("Jarvis Active...")
                        audio = r.listen(source)

                        command = r.recognize_google(audio)

                        print("Command:", command)

                        processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print("Error:", e)