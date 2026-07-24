# Jarvis — Assistente de Prática de Conversação com IA

## Visão geral

Assistente de IA pessoal, rodando **100% local e gratuito**, pra praticar conversação
em outros idiomas falando em voz alta. Você fala, ele transcreve, aponta erros de
gramática/construção, sugere a forma correta, e responde pra manter a conversa
fluindo — com resposta em áudio também.

Nome do projeto: **Jarvis** (nome de ativação por voz, a ser implementado depois).

## Restrições do projeto (importantes, não esquecer)

- **Custo: até R$50**, e a meta real é **R$0** — tudo deve rodar local, sem depender
  de API paga. Só considerar serviço pago como experimento pontual, nunca como
  dependência do funcionamento básico.
- **Hardware**: notebook sem GPU dedicada (Intel i7-1355U, 16GB RAM, gráfico
  integrado Iris Xe). Isso limita o tamanho dos modelos de IA que rodam de forma
  viável (modelos pequenos/médios, não os "grandes" de mercado).
- **Uso sob demanda**: o app só fica "ouvindo" enquanto está aberto e ativo. Não é
  um serviço rodando em background o tempo todo no sistema.
- Ninguém aqui deve implementar código sem o usuário entender o "porquê" —
  o objetivo também é aprender fazendo.

## Arquitetura (pipeline)

```
[Wake word "Jarvis"] → Microfone → VAD (detecta início/fim da fala)
    → Whisper (speech-to-text) → LLM local (analisa erro + gera resposta)
    → TTS (text-to-speech) → Alto-falante → volta a esperar "Jarvis"
```

Peças e ferramentas escolhidas (todas gratuitas/locais):

| Peça | Ferramenta | Status |
|---|---|---|
| Transcrição de voz | Whisper (via `faster-whisper`) | ✅ decidido |
| Cérebro (analisa erro + responde) | LLM local via Ollama (ex: Llama 3.1) | ✅ decidido |
| Voz de resposta | pyttsx3 (v1) → Piper/XTTS (v2, voz mais natural) | ✅ decidido p/ v1 |
| Detecção de início/fim de fala | VAD (webrtcvad ou silero-vad) | 🔜 v2 |
| Palavra de ativação ("Jarvis") | openWakeWord | 🔜 v2 |
| Interface visual | Tkinter (simples) → possivelmente algo mais elaborado depois | 🔜 v2/v3 |

## Funcionalidades — v1 (MVP, foco atual)

O essencial, funcionando de ponta a ponta, sem frescura:

1. Você aperta Enter, fala, aperta Enter de novo pra parar (push-to-talk)
2. O programa transcreve o que você falou (Whisper)
3. O LLM analisa se teve erro gramatical / de construção de frase
4. Se teve erro: mostra a forma correta + explicação simples
5. Se não teve erro: confirma que está certo
6. Gera uma resposta pra continuar a conversa (no idioma escolhido, fixo por enquanto)
7. Fala essa resposta em voz alta (TTS)
8. Repete o ciclo

**Idioma no v1: fixo**, definido no código antes de rodar (ex: sempre inglês).

## Funcionalidades — v2 (próximos passos, nessa ordem sugerida)

1. **Ativação por voz (VAD)** — trocar o "aperte Enter" por detecção automática de
   quando você começou/parou de falar.
2. **Wake word "Jarvis"** — o app fica ouvindo em baixo custo de processamento e só
   ativa a gravação de verdade quando ouve "Jarvis".
3. **Interface visual simples** — janela (Tkinter) mostrando status:
   "🎙️ Ouvindo...", "🤔 Pensando...", "🗣️ Falando..." em vez de só terminal.
4. **Multi-idioma automático** — detectar o idioma que você está falando (o Whisper
   já faz isso sozinho) e responder automaticamente nesse mesmo idioma, sem precisar
   fixar no código antes. Ex: você fala em espanhol, ele responde em espanhol; muda
   pra inglês no meio da conversa, ele acompanha.

## Fora de escopo por enquanto (não fazer ainda, evitar se perder)

- Voz mais realista (Piper/XTTS) — só depois do pipeline básico estar validado
- Salvar histórico de conversas / banco de dados de erros recorrentes
- Dashboard de evolução (métricas, gráficos de progresso)
- Interface visual mais elaborada (tipo Electron, esfera animada estilo filme)
- Qualquer serviço pago (API OpenAI, ElevenLabs, etc.) — só considerar bem mais pra
  frente, e só como teste pontual

## Decisões já tomadas (pra não reabrir debate)

- **Local em vez de API paga**: escolhido pela restrição de orçamento (~R$0) e
  porque não há limite de uso.
- **Um único LLM faz duas tarefas** (analisar erro + responder), numa única
  chamada retornando JSON estruturado — mais simples que usar 2 modelos separados.
- **App sob demanda, não serviço em background**: alinhado com o desejo de só usar
  quando quiser treinar, não ficar consumindo recursos do notebook o tempo todo.
