import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 125)

vozes = engine.getProperty("voices")

# índice 1 = Zira (feminina, en-US) | índice 2 = David (masculina, en-US)
engine.setProperty("voice", vozes[2].id)

print(f"Voz selecionada: {vozes[2].name}")

texto = "Hello, this is a test. Can you understand what I am saying?"
print(f"Falando com a voz {vozes[2].name}: {texto}")
engine.say(texto)
engine.runAndWait()