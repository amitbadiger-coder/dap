import speech_recognition as sr
import pyttsx3
import requests
import re

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print("🗣️ You said:", command)
            return command.lower()
        except:
            speak("Sorry, I didn't understand that.")
            return ""

def weather(city="Patan"):
    API_KEY = "f86d8662f21b8772236cd6b2420205b5"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        location = data['name']
        return f"The weather in {location} is {desc} with a temperature of {temp} degrees Celsius."
    else:
        return f"Failed to get weather. Error: {data.get('message', 'Unknown error')}"

def extract_city(command):
    match = re.search(r"weather (in|of)\s+([a-zA-Z\s]+)", command)
    if match:
        return match.group(2).strip()
    return None

# 🔁 Main assistant loop
def run_assistant():
    speak("Assistant is now running. Say something!")

    while True:
        command = listen_command()

        if "weather" in command:
            city = extract_city(command)
            if city:
                report = weather(city)
                speak(report)
            else:
                speak("Please mention the city after saying weather of or in.")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            break

        else:
            speak("I'm listening. You can ask about weather or say stop to exit.")

# 🟢 Call only this to start the assistant loop — not the weather directly
run_assistant()
