# Jarvis — Assistente de Prática de Conversação com IA

🇺🇸 [English version here](README.md)

Assistente de IA pessoal que ajuda a praticar conversação em outro idioma falando
em voz alta. Você fala, ele transcreve o que você disse, aponta erros de gramática,
sugere a forma correta, e responde pra manter a conversa fluindo — com resposta em
áudio também.

Projeto criado como forma de aprender como sistemas de IA diferentes (transcrição
de voz, LLM, texto-em-voz) podem ser combinados num único pipeline, rodando
**100% local e de graça**.

## Como funciona (pipeline)

```
Microfone → Whisper (voz-em-texto) → LLM local via Ollama (analisa erro + responde)
    → pyttsx3 (texto-em-voz) → Alto-falante
```

Três sistemas de IA diferentes trabalhando juntos:
- **Whisper** (via `faster-whisper`) — transcreve a fala em texto, 100% local
- **LLM local via Ollama** (Llama 3.1) — analisa erros gramaticais e gera a resposta, 100% local
- **pyttsx3** — texto-em-voz offline

## Por que essas escolhas

- **Tudo local, custo zero**: sem gastar com API, sem depender de internet depois
  dos modelos baixados. Escolhido por uma restrição real de orçamento (~R$0).
- **Roda num notebook sem GPU dedicada** (testado num Intel i7-1355U, 16GB RAM,
  gráfico integrado) — prova de que um pipeline de IA útil não exige hardware caro,
  desde que se escolha o tamanho certo de modelo.
- **Um único LLM faz duas tarefas** (analisar erro + gerar resposta) numa única
  chamada estruturada em JSON, em vez de rodar dois modelos separados.
- **Uso sob demanda, não um serviço em background**: o app só "ouve" enquanto está
  aberto e rodando — não fica consumindo recursos escondido o tempo todo.

## Funcionalidades (v1 — atual)

1. Aperta Enter, fala, grava por um tempo fixo
2. O Whisper transcreve o que você falou
3. O LLM verifica se teve erro gramatical / construção não natural
4. Se teve erro: mostra a forma correta + explicação breve (em português)
   e fala a correção em voz alta
5. Se não teve erro: confirma que estava certo
6. Gera uma resposta pra manter a conversa fluindo, no idioma escolhido
7. Fala essa resposta em voz alta

**Idioma no v1: fixo**, definido no código antes de rodar (ex: sempre inglês).

## Limitações conhecidas (v1)

- Tempo de gravação fixo (ainda sem detecção automática de silêncio/voz)
- Erros ocasionais de transcrição em palavras parecidas foneticamente
  (ex: "the" vs "this")
- O LLM às vezes não captura nuances sutis de estilo (pega bem erros
  gramaticais claros, mas nem toda nuance estilística)
- Demora perceptível entre falar e receber a resposta (vários modelos locais
  rodando em sequência na CPU)

## Como rodar

### 1. Instalar o Ollama e baixar um modelo
```bash
# instale o Ollama: https://ollama.com
ollama pull llama3.1
ollama serve   # deixa rodando num terminal separado
```

### 2. Criar ambiente virtual e instalar dependências
```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS/Linux

pip install -r requirements.txt
```

### 3. Rodar
```bash
python main.py
```

## Roadmap (v2)

- [ ] Detecção automática de voz (VAD) — trocar o "aperte Enter" por detecção
      automática de início/fim da fala
- [ ] Palavra de ativação ("Jarvis") usando openWakeWord
- [ ] Interface visual simples (Tkinter) em vez de só terminal
- [ ] Detecção automática de multi-idioma — responder no idioma que o usuário
      falou, em vez de um idioma-alvo fixo
- [ ] Voz de TTS melhor (Piper ou XTTS) em vez do pyttsx3
- [ ] Otimização de latência

## Estrutura do projeto

```
jarvis/
├── main.py              # loop principal
├── requirements.txt
├── README.md
├── README.pt-BR.md
└── docs/
    └── PROJETO.md        # especificação completa do projeto
```

## Tecnologias

Python · faster-whisper (Whisper) · Ollama (Llama 3.1) · pyttsx3 · sounddevice
