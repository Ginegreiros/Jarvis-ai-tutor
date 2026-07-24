import sounddevice as sd
import numpy as np
import wave

SAMPLE_RATE = 16000
DURACAO = 5 

print ("Gravando por 5 segundos, fale algo...")
audio = sd.rec(int(DURACAO * SAMPLE_RATE), samplerate = SAMPLE_RATE, channels = 1)
sd.wait()
print ("Gravação finalizada!")

with wave.open("teste.wav", "w") as wf:
    wf.setnchannels(1)
    wf.setsampwidth(2)
    wf.setframerate(SAMPLE_RATE)
    wf.writeframes((audio * 32767).astype(np.int16).tobytes())

print("Salvo como teste.wav")