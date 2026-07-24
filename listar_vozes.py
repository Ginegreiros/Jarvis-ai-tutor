import pyttsx3

engine = pyttsx3.init()
vozes = engine.getProperty("voices")

for i, voz in enumerate(vozes):
    print(f"{i}: {voz.name} — {voz.languages} — id: {voz.id}")