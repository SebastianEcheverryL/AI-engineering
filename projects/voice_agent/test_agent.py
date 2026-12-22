# No modifiques las pruebas. Corre:  python test_agent.py
from agent import responder

casos = [
    ("Quiero agendar.", "agendar"),
    ("Quiero cancelar mi cita.", "cancelar"),
    ("Pásame con un asesor.", "humano"),
    ("Quiero solicitar información.", "desconocido"),
    ("Los quiero felicitar.", "desconocido"),
    ("Adiós.", "salir"),
    ("", "desconocido"),
]
for texto, esperado in casos:
    intent, respuesta = responder(texto)
    assert intent == esperado, f"{texto!r}: esperado {esperado}, salió {intent}"
    assert respuesta, texto
print("✅ agente listo para hablar")
