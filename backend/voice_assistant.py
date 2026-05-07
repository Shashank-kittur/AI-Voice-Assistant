from google import genai
import speech_recognition as sr
import pyttsx3
import sounddevice as sd
import numpy as np 

# 🔐 Gemini
client = genai.Client(api_key="AIzaSyCt4BB0FmszcrJ3_BHq2HEWEt6YNCxGOZE")
MODEL = "models/gemini-2.5-flash"

# 🔊 TTS
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# 🎤 STT
recognizer = sr.Recognizer()

def listen():
    fs = 16000
    duration = 6

    print("Listening...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()

    return sr.AudioData(audio.tobytes(), fs, 2)

print("🎤 Voice AI Assistant Ready (say exit to quit)")
speak("Hello, I am ready")

conversation = "You are a helpful AI assistant.\n"

while True:
    try:
        audio_data = listen()
        user_text = recognizer.recognize_google(audio_data)

        print("You:", user_text)

        if user_text.lower() in ["exit", "quit", "stop"]:
            speak("Goodbye")
            break

        conversation += f"\nUser: {user_text}\nAI:"

        response = client.models.generate_content(
            model=MODEL,
            contents=conversation
        )

        ai_text = response.text.strip()
        print("AI:", ai_text)

        speak(ai_text)
        conversation += ai_text

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")

    except Exception as e:
        print("Error:", e)
        speak("An error occurred.")
