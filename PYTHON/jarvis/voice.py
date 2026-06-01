import speech_recognition as sr
import pyttsx3
import requests
import time

engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(text):
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def listen(timeout=5):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=timeout)
            text = recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text.lower()
        except:
            return None

def ask_jarvis(text):
    try:
        res = requests.post(
            'http://127.0.0.1:8000/api/jarvis/',
            json={'input': text, 'device': 'laptop'},
            timeout=10
        )
        return res.json().get('response', 'No response')
    except:
        return "Could not connect to JARVIS server."

def main():
    speak("JARVIS standing by. Say Hey JARVIS to wake me up.")

    while True:
        print("\nWaiting for wake word...")
        wake = listen(timeout=50)

        if wake is None:
            continue

        if 'hey jarvis' in wake or 'jarvis' in wake:
            speak("Yes Sachiv, I'm listening.")

            command = listen(timeout=8)

            if command is None:
                speak("I didn't catch that. Say Hey JARVIS again when ready.")
                continue

            if any(word in command for word in ['exit', 'quit', 'goodbye', 'bye']):
                speak("Goodbye Sachiv. Going offline.")
                break

            response = ask_jarvis(command)
            speak(response)
            time.sleep(0.5)

if __name__ == "__main__":
    main()