# Jarvis — AI Conversation Practice Assistant

🇧🇷 [Versão em português aqui](README.pt-BR.md)

A personal AI assistant that helps you practice speaking a foreign language out loud.
You speak, it transcribes what you said, points out grammar mistakes, suggests the
correct way to say it, and replies to keep the conversation going — with a spoken
audio reply too.

Built as a learning project to understand how different AI systems (speech-to-text,
LLMs, text-to-speech) can be combined into a single pipeline, running **100% locally
and for free**.

## How it works (pipeline)

```
Microphone → Whisper (speech-to-text) → Local LLM via Ollama (error analysis + reply)
    → pyttsx3 (text-to-speech) → Speaker
```

Three different AI systems working together:
- **Whisper** (via `faster-whisper`) — transcribes speech to text, fully local
- **Local LLM via Ollama** (Llama 3.1) — analyzes grammar and generates a reply, fully local
- **pyttsx3** — offline text-to-speech

## Why these choices

- **Everything local, zero cost**: no API bills, no internet dependency once models
  are downloaded. Chosen due to a strict ~$0 budget constraint.
- **Runs on a laptop with no dedicated GPU** (tested on an Intel i7-1355U, 16GB RAM,
  integrated graphics) — proof that a useful AI pipeline doesn't require expensive
  hardware if you pick the right model sizes.
- **A single LLM handles two tasks** (grammar analysis + conversational reply) in one
  structured JSON response, instead of running two separate models.
- **On-demand, not a background service**: the app only listens while it's open and
  running — it's not a service silently consuming resources all the time.

## Features (v1 — current)

1. Press Enter, speak, it records for a fixed duration
2. Whisper transcribes what you said
3. The LLM checks for grammar mistakes / unnatural phrasing
4. If there's a mistake: shows the correct form + a short explanation (in Portuguese)
   and speaks the correction out loud
5. If there's no mistake: confirms it was correct
6. Generates a reply to keep the conversation going, in the target language
7. Speaks that reply out loud

**Language in v1: fixed**, set in the code before running (e.g. always English).

## Known limitations (v1)

- Fixed recording duration (no automatic silence/voice detection yet)
- Occasional transcription errors on words that sound alike (e.g. "the" vs "this")
- The LLM sometimes misses subtle phrasing nuances (it catches clear grammar
  mistakes reliably, but not every stylistic nuance)
- Noticeable latency between speaking and getting a reply (multiple local models
  running sequentially on CPU)

## Setup

### 1. Install Ollama and pull a model
```bash
# install Ollama: https://ollama.com
ollama pull llama3.1
ollama serve   # keep this running in a separate terminal
```

### 2. Create a virtual environment and install dependencies
```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS/Linux

pip install -r requirements.txt
```

### 3. Run
```bash
python main.py
```

## Roadmap (v2)

- [ ] Voice Activity Detection (VAD) — replace "press Enter" with automatic
      speech start/end detection
- [ ] Wake word ("Jarvis") using openWakeWord
- [ ] Simple visual interface (Tkinter) instead of terminal-only
- [ ] Automatic multi-language detection — reply in whatever language the user
      spoke, instead of a fixed target language
- [ ] Better TTS voice (Piper or XTTS) instead of pyttsx3
- [ ] Latency optimization

## Project structure

```
jarvis/
├── main.py              # main loop
├── requirements.txt
├── README.md
├── README.pt-BR.md
└── docs/
    └── PROJETO.md        # full project spec (in Portuguese)
```

## Tech stack

Python · faster-whisper (Whisper) · Ollama (Llama 3.1) · pyttsx3 · sounddevice
