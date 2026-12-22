# Voice agent v0 (30 min)

Micrófono → STT (faster-whisper) → tu grafo de LangGraph → TTS (pyttsx3). Todo local y gratis.

## Instalar (en la raíz del repo, con el .venv activo)
    pip install "langgraph>=1.0,<2" faster-whisper sounddevice pyttsx3

## Tu parte: crea `agent.py`
1. (10 min) `responder(texto) -> (intent, respuesta)` usando tu grafo del lunes, con un intent nuevo: `salir`.
2. (5 min) `python test_agent.py` en verde.
3. (10 min) Un loop: `escuchar()` → `responder()` → `hablar()`, hasta que el intent sea `salir`.
   Impórtalos de `audio_io` dentro de `main()`, para que las pruebas no carguen el modelo.
4. (5 min) Háblale 5 frases y anota abajo qué entendió mal y cuánto tardó el STT.

## Pistas
- Además de `salir`, otras dos pruebas fallan con tu router actual. Mira qué letras hay dentro de "solicitar".
- Busca palabras completas, no pedazos de texto. Ojo con la puntuación que agrega el STT.

## Notas de la prueba con voz
| Dije | Entendió | STT (s) |
|---|---|---|
| | | |
