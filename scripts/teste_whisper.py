from faster_whisper import WhisperModel

modelo = WhisperModel("small", device="cpu", compute_type="int8")

print ("transcrevendo teste.wav...")
segmentos, info = modelo.transcribe("teste.wav", language = None)

print(f"Igioma detectado: {info.language } (confiança: {info.language_probability:.2f})")

print("Texto transcrito:")

for segmento in segmentos:

    print(segmento.text)