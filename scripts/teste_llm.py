import requests
import json

texto_usuario = "I are very happy today"  # frase de teste com erro proposital

prompt_sistema = """You are a friendly English tutor. The user said a sentence out loud.
Check if there's a grammar mistake. Respond ONLY with valid JSON in this format:
{
  "has_error": true or false,
  "correction": "corrected sentence, or empty string",
  "explanation": "short explanation in Portuguese, or empty string",
  "reply": "a short reply in English to continue the conversation"
}"""

resposta = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.1",
        "system": prompt_sistema,
        "prompt": texto_usuario,
        "stream": False,
        "format": "json",
    },
)

dados = json.loads(resposta.json()["response"])

print("Tem erro?", dados["has_error"])
print("Correção:", dados["correction"])
print("Explicação:", dados["explanation"])
print("Resposta pra continuar:", dados["reply"])