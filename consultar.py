import chromadb
import requests

# 1. Conectarse a la misma base de datos vectorial que ya creamos
cliente = chromadb.PersistentClient(path="./chroma_db")
coleccion = cliente.get_collection(name="manual_automatizacion")

def buscar_contexto(pregunta, n_resultados=3):
    resultados = coleccion.query(
        query_texts=[pregunta],
        n_results=n_resultados
    )
    fragmentos = resultados["documents"][0]
    return "\n\n".join(fragmentos)

def preguntar_a_ollama(pregunta, contexto):
    prompt = f"""Responde la pregunta usando SOLO la siguiente informacion de contexto.
Si la respuesta no esta en el contexto, di que no tienes esa informacion.

Contexto:
{contexto}

Pregunta: {pregunta}

Respuesta:"""

    respuesta = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )
    return respuesta.json()["response"]

# Loop de preguntas interactivo
print("Chatbot RAG listo. Escribe 'salir' para terminar.\n")
while True:
    pregunta = input("Tu pregunta: ")
    if pregunta.lower() == "salir":
        break

    contexto = buscar_contexto(pregunta)
    respuesta = preguntar_a_ollama(pregunta, contexto)
    print(f"\nRespuesta: {respuesta}\n")