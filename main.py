import os
import speech_recognition as sr
from kokoro import KPipeline
import soundfile as sf

r = sr.Recognizer()

pipeline = KPipeline(lang_code="a")


def speak(text):
    audio = pipeline(text, voice="af_heart")

    for i, (gs, ps, audio) in enumerate(audio):
        sf.write("/tmp/anna.wav", audio, 24000)

    os.system("aplay /tmp/anna.wav")


while True:
    with sr.Microphone() as source:
        print("Speak...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print("You:", text)
    except:
        print("Didn't understand.")
        continue

    text = text.lower()
    if text == "firefox" or text == "open firefox":
        speak("Opening Firefox")
        os.system("firefox")
    elif text == "spotify" or text == "open spotify":
        speak("Opening Spotify")
        os.system("flatpak run com.spotify.Client")
    elif text == "who are you" or text == "what is your name" or text == "hu r u":
        speak("I am Ana, your virtual assistant.")
    elif text == "exit":
        speak("Goodbye")
        break
    else:
        speak("I don't know that command.")
