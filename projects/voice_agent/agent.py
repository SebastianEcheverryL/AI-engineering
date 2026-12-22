from typing import TypedDict
from langgraph.graph import StateGraph, START, END
import re


class Llamada(TypedDict):
    texto: str
    intent: str
    respuesta: str

def clasificar(state: Llamada):
    t = set(re.findall(r"\w+", state["texto"].lower()))
    if "cancelar" in t:
        return {"intent": "cancelar"}
    if t & {"adios", "adiós", "salir", "chao"}:
        return {"intent": "salir"}
    if any(p in t for p in("agendar", "cita")):
        return {"intent": "agendar"}
    if any(p in t for p in("persona", "asesor")):
        return {"intent": "humano"}
    return {"intent": "desconocido"}

def cancelar(state: Llamada):
    return {"respuesta": "Voy a cancelar tu cita."}

def responder(texto: str) -> tuple[str, str]:
    r = bot.invoke({"texto": texto, "intent": "", "respuesta": ""})
    return r["intent"], r["respuesta"]

def agendar(state: Llamada):
    return {"respuesta": "Vamos a agendar tu cita."}

def humano(state: Llamada):
    return {"respuesta": "Te transfiero con una persona."}

def desconocido(state: Llamada):
    return {"respuesta": "No te entendí. ¿Quieres agendar o cancelar?"}

def salir(state: Llamada):
    return {"respuesta": "Hasta luego."}

def rutear(state: Llamada) -> str:
    return state["intent"]

g = StateGraph(Llamada)
g.add_node("clasificar", clasificar)
g.add_node("cancelar", cancelar)
g.add_node("agendar", agendar)
g.add_node("humano",humano)
g.add_node("desconocido", desconocido)
g.add_node("salir", salir)
g.add_edge(START, "clasificar")
g.add_conditional_edges("clasificar", rutear, ["cancelar", "agendar", "humano", "desconocido", "salir"])
# TODO: add_edge de cada uno de los 4 nodes a END
g.add_edge("cancelar", END)
g.add_edge("agendar", END)
g.add_edge("humano", END)
g.add_edge("desconocido", END)
g.add_edge("salir", END)
bot = g.compile()

def main():
    from audio_io import escuchar, hablar
    while True:
        texto = escuchar()
        intent, respuesta = responder(texto)
        hablar(respuesta)
        if intent =="salir":
            break

if __name__ == "__main__":
    main()