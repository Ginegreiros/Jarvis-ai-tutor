import sounddevice as sd
import numpy as np
import wave
import requests
import json
import pyttsx3
from faster_whisper import WhisperModel

SAMPLE_RATE = 16000
DURACAO = 10  # segundos por fala
IDIOMA_TREINO = "en"  # idioma que você está PRATICANDO (o que você fala)

print("Carregando modelo Whisper...")
modelo_whisper = WhisperModel("medium", device="cpu", compute_type="int8")
print("Pronto!\n")

PROMPT_SISTEMA = """You are a friendly tutor helping the user practice speaking {idioma}.
Check if there's a grammar mistake or unnatural phrasing in what they said.
Respond ONLY with valid JSON in this format:
{{
  "has_error": true or false,
  "correction": "corrected sentence, or empty string if no error",
  "explanation": "short explanation in Portuguese, or empty string if no error",
  "reply": "a short reply in {idioma} to continue the conversation"
}}"""


def gravar():
    print(f"🎙️  Gravando por {DURACAO} segundos, fale agora...")
    audio = sd.rec(int(DURACAO * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1)
    sd.wait()
    with wave.open("fala.wav", "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())


def transcrever():
    segmentos, info = modelo_whisper.transcribe(
      "fala.wav", language=IDIOMA_TREINO, vad_filter=True, beam_size=5,
      condition_on_previous_text=False
    )
    texto = " ".join(s.text.strip() for s in segmentos)
    return texto


def analisar_e_responder(texto_usuario):
    prompt = PROMPT_SISTEMA.format(idioma="English")
    resposta = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1",
            "system": prompt,
            "prompt": texto_usuario,
            "stream": False,
            "format": "json",
        },
    )
    return json.loads(resposta.json()["response"])

def falar(texto):
    engine = pyttsx3.init()
    engine.setProperty("rate", 125)
    vozes = engine.getProperty("voices")
    engine.setProperty("voice", vozes[1].id)
    engine.say(texto)
    engine.runAndWait()
    engine.stop()

# Loop principal
while True:
    entrada = input("\nAperte ENTER pra falar (ou digite 'sair' pra encerrar): ")
    if entrada.lower() == "sair":
        print("Até mais!")
        break

    gravar()
    print("📝 Transcrevendo...")
    texto = transcrever()
    print(f"Você disse: \"{texto}\"")

    print("🤔 Analisando...")
    resultado = analisar_e_responder(texto)

    if resultado["has_error"]:
        print(f"\n⚠️  Forma correta: {resultado['correction']}")
        print(f"💡 Por quê: {resultado['explanation']}")
    else:
        print("\n✅ Sem erros, mandou bem!")

    print(f"\n🗣️  {resultado['reply']}")
    falar(resultado['reply'])