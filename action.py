import text_to_speech
import Speech_to_text
import datetime
import webbrowser
import weather
import news
import random
import os
import pyautogui
import subprocess
import pyjokes
import re

# Keep track of browser windows
open_tabs = []

def Action(data):
    user_data = data.lower()

    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the computer show up late to work? It had a hard drive!",
        "Why don’t skeletons fight each other? They don’t have the guts.",
        "What do you get if you cross a cat with a dark horse? Kitty Perry.",
        "How do you organize a space party? You planet!"
    ]

    if "your name" in user_data:
        text_to_speech.text_to_speech("My name is BUDDY.")
        return "My name is BUDDY."

    elif "hello" in user_data or "hi" in user_data:
        text_to_speech.text_to_speech("Hello sir, how can I help you today?")
        return "Hello sir, how can I help you today?"

    elif "good morning" in user_data:
        text_to_speech.text_to_speech("Good morning sir.")
        return "Good morning sir."

    elif "time now" in user_data or "current time" in user_data:
        now = datetime.datetime.now().strftime("%H:%M")
        text_to_speech.text_to_speech(f"The time is {now}")
        return f"The time is {now}"

    elif "date" in user_data:
        today = datetime.datetime.today().strftime("%B %d, %Y")
        text_to_speech.text_to_speech(f"Today is {today}")
        return f"Today is {today}"

    elif "shutdown" in user_data or "exit" in user_data or "close buddy" in user_data:
        text_to_speech.text_to_speech("Ok sir.")
        return "ok sir"

    elif "play music" in user_data:
        webbrowser.open("https://gaana.com/")
        open_tabs.append("gaana")
        text_to_speech.text_to_speech("Opening Gaana.com for you.")
        return "Opening Gaana.com for you."

    elif "open youtube" in user_data:
        webbrowser.open("https://youtube.com/")
        open_tabs.append("youtube")
        text_to_speech.text_to_speech("Opening YouTube for you.")
        return "Opening YouTube for you."

    elif "open google" in user_data:
        webbrowser.open("https://google.com/")
        open_tabs.append("google")
        text_to_speech.text_to_speech("Opening Google for you.")
        return "Opening Google for you."

    elif "close" in user_data:
        # Closes the current active tab or browser window using pyautogui
        pyautogui.hotkey('ctrl', 'w')
        text_to_speech.text_to_speech("Closing the last opened window.")
        return "Closed the last opened window."

    elif "weather" in user_data:
        match = re.search(r"weather (in|of)\s+([a-zA-Z\s]+)", user_data)
        if match:
            city = match.group(2).strip()  # Extract the city name
            report = weather.weather(city)  # Get weather for the city
        else:
            report = weather.weather()  # fallback to default city
        text_to_speech.text_to_speech(report)
        return report

    elif "news" in user_data or "headlines" in user_data:
        news_report = news.get_india_news()
        text_to_speech.text_to_speech(news_report)
        return news_report

    elif "joke" in user_data or "make me laugh" in user_data:
        joke = random.choice(jokes)
        text_to_speech.text_to_speech(joke)
        return joke

    elif "fact" in user_data:
        facts = [
            "Bananas are berries, but strawberries aren't.",
            "Honey never spoils. Archaeologists have found 3000-year-old honey in Egyptian tombs!",
            "Octopuses have three hearts.",
            "A day on Venus is longer than a year on Venus."
        ]
        fact = random.choice(facts)
        text_to_speech.text_to_speech(fact)
        return fact

    elif "open notepad" in user_data:
        subprocess.Popen(['notepad.exe'])
        text_to_speech.text_to_speech("Opening Notepad.")
        return "Opening Notepad."

    elif "open calculator" in user_data:
        subprocess.Popen(['calc.exe'])
        text_to_speech.text_to_speech("Opening Calculator.")
        return "Opening Calculator."

    else:
        text_to_speech.text_to_speech("Sorry, I didn't understand that.")
        return "Sorry, I didn't understand that."
