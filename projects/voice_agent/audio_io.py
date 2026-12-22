"""Plomería de audio: ya viene hecha. Tu trabajo es agent.py."""
import time
import sounddevice as sd
import pyttsx3
from faster_whisper import WhisperModel

SR = 16000
_modelo = WhisperModel("base", device="cpu", compute_type="int8")  # la 1.ª vez descarga el modelo


def escuchar(segundos: float = 4) -> str:
    """Graba del micrófono y devuelve el texto (STT)."""
    input("Enter y habla...")
    audio = sd.rec(int(segundos * SR), samplerate=SR, channels=1, dtype="float32")
    sd.wait()
    t0 = time.perf_counter()
    partes, _ = _modelo.transcribe(audio.flatten(), language="es")
    texto = " ".join(p.text.strip() for p in partes)  # aquí ocurre la transcripción
    print(f"Tú: {texto!r}  (STT {time.perf_counter() - t0:.2f} s)")
    return texto


def hablar(texto: str) -> None:
    """Dice el texto en voz alta (TTS)."""
    print("Bot:", texto)
    motor = pyttsx3.init()
    motor.say(texto)
    motor.runAndWait()
