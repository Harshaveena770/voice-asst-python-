import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit

# Initialize speech engine
engine = pyttsx3.init()
engine.say("Hello! I am your voice assistant.")
engine.runAndWait()

# Function to make assistant speak
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen and recognize speech
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("⏳ Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"👉 You said: {query}")
    except Exception as e:
        print("❌ Sorry, could not understand. Please say again.")
        return ""
    return query.lower()

# Main program loop
while True:
    command = take_command()

    if "hello" in command:
        speak("Hello! How are you?")
    
    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")
    
    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today’s date is {date}")

    elif "search" in command:
        topic = command.replace("search", "")
        speak(f"Searching {topic} on Google")
        pywhatkit.search(topic)

    elif "play" in command:
        song = command.replace("play", "")
        speak(f"Playing {song} on YouTube")
        pywhatkit.playonyt(song)

    elif "exit" in command or "quit" in command:
        speak("Goodbye! Have a great day!")
        break

    else:
        if command:  # avoid empty response
            speak("I didn’t understand that. Can you please repeat?")
