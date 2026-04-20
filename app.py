import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import pywhatkit
import os
import pyjokes
import pyautogui
import requests
from time import sleep
from pywikihow import search_wikihow
import tkinter as tk
from tkinter import ttk
import threading

# =========================
# GYAN AI ASSISTANT
# Developed by: Rahul Ranjan
# =========================

# -------- Voice Engine --------
engine = pyttsx3.init()
engine.setProperty("rate", 175)
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)

listening = False


# -------- Speak Function --------
def speak(text):
    engine.say(text)
    engine.runAndWait()


# -------- Update Status --------
def update_status(text):
    status_label.config(text=text)
    root.update()


# -------- Wish Me --------
def wish_me():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning Rahul")
    elif hour < 18:
        speak("Good Afternoon Rahul")
    else:
        speak("Good Evening Rahul")

    speak("I am Gyan. How can I help you?")


# -------- Take Voice Command --------
def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        update_status("🎤 Listening...")
        recognizer.pause_threshold = 1

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
        except:
            return "none"

    try:
        update_status("🔍 Recognizing...")
        query = recognizer.recognize_google(audio, language="en-in")
        update_status("You said: " + query)
        return query.lower()

    except:
        return "none"


# -------- Weather --------
def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=3"
        data = requests.get(url).text
        speak(data)
        update_status(data)
    except:
        speak("Unable to fetch weather")


# -------- Open Apps --------
def open_app(query):
    if "youtube" in query:
        os.system("start https://youtube.com")

    elif "google" in query:
        os.system("start https://google.com")

    elif "instagram" in query:
        os.system("start https://instagram.com")

    elif "facebook" in query:
        os.system("start https://facebook.com")

    elif "notepad" in query:
        os.system("notepad")

    elif "calculator" in query:
        os.system("calc")

    elif "paint" in query:
        os.system("mspaint")

    elif "chrome" in query:
        os.system("start chrome")

    else:
        speak("App not found")


# -------- Main Assistant --------
def run_gyan():
    global listening
    listening = True

    wish_me()

    while listening:
        query = take_command()

        if query == "none":
            continue

        elif "time" in query:
            time_now = datetime.datetime.now().strftime("%I:%M %p")
            speak("Current time is " + time_now)

        elif "date" in query:
            date_now = datetime.datetime.now().strftime("%d %B %Y")
            speak("Today's date is " + date_now)

        elif "wikipedia" in query:
            speak("Searching Wikipedia")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=2)
            speak(result)

        elif "play" in query:
            song = query.replace("play", "")
            speak("Playing " + song)
            pywhatkit.playonyt(song)

        elif "joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)

        elif "weather" in query:
            speak("Tell me city name")
            city = take_command()
            get_weather(city)

        elif "open" in query:
            open_app(query)

        elif "search" in query:
            speak("What should I search?")
            term = take_command()
            pywhatkit.search(term)

        elif "screenshot" in query:
            speak("Taking screenshot")
            sleep(2)
            img = pyautogui.screenshot()
            img.save("screenshot.png")
            speak("Screenshot saved")

        elif "how to" in query:
            query = query.replace("how to", "")
            result = search_wikihow(query, max_results=1)
            if result:
                speak(result[0].summary)

        elif "shutdown" in query:
            os.system("shutdown /s /t 5")

        elif "restart" in query:
            os.system("shutdown /r /t 5")

        elif "stop" in query or "bye" in query:
            speak("Goodbye Rahul")
            listening = False
            break

        else:
            speak("Sorry I did not understand")


# -------- Thread Start --------
def start_thread():
    threading.Thread(target=run_gyan).start()


# -------- Stop --------
def stop_gyan():
    global listening
    listening = False
    speak("Stopped")


# =========================
# GUI
# =========================

root = tk.Tk()
root.title("GYAN AI Assistant")
root.geometry("550x400")
root.config(bg="#0a0a0a")

title = tk.Label(
    root,
    text="GYAN - Smart AI Assistant",
    font=("Arial", 20, "bold"),
    fg="#00ff99",
    bg="#0a0a0a"
)
title.pack(pady=20)

status_label = tk.Label(
    root,
    text="Press Start Button",
    font=("Arial", 12),
    fg="white",
    bg="#0a0a0a"
)
status_label.pack(pady=20)

btn_frame = tk.Frame(root, bg="#0a0a0a")
btn_frame.pack(pady=30)

start_btn = ttk.Button(btn_frame, text="🎤 Start", command=start_thread)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = ttk.Button(btn_frame, text="⛔ Stop", command=stop_gyan)
stop_btn.grid(row=0, column=1, padx=10)

exit_btn = ttk.Button(btn_frame, text="❌ Exit", command=root.destroy)
exit_btn.grid(row=0, column=2, padx=10)

footer = tk.Label(
    root,
    text="Developed by Rahul Ranjan",
    fg="gray",
    bg="#0a0a0a"
)
footer.pack(side="bottom", pady=20)

root.mainloop()