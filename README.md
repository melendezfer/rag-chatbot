RAG Chatbot — Consultas en español sobre documentos PDF
Chatbot que responde preguntas basándose exclusivamente en el contenido de documentos PDF, usando búsqueda vectorial local y un modelo de lenguaje servido por Ollama. 100% local, sin APIs externas de pago.

Python 3 ChromaDB Ollama 100% local
Especificación
Objetivo
Permitir hacer preguntas en lenguaje natural sobre el contenido de un PDF, recibiendo respuestas basadas únicamente en ese documento — evitando que el modelo invente información (alucinaciones).

Entradas
Un archivo PDF en español (el documento fuente)
Una pregunta en lenguaje natural, escrita por el usuario
Salidas
Una respuesta en texto generada por el modelo, fundamentada en fragmentos del PDF
Si la información no está en el documento, debe indicarlo explícitamente — no debe inventar
Criterios de éxito
La respuesta debe ser coherente con el contenido real del PDF (verificable manualmente)
Si la pregunta no tiene relación con el documento, el sistema lo declara en vez de alucinar
Todo el procesamiento ocurre en local — ningún dato sale a servicios externos
Fuera de alcance (por ahora)
Memoria de conversación (cada pregunta es independiente)
Soporte para múltiples PDFs simultáneos
Interfaz web — por ahora es CLI

Arquitectura
PDF
│
▼
indexar.py → extrae texto, lo fragmenta, genera embeddings
│
▼
ChromaDB → almacena los fragmentos como vectores (./chroma_db)
│
▼
consultar.py → recibe pregunta, busca fragmentos relevantes,
arma el prompt y consulta a Ollama
│
▼
Ollama (llama3.2) → genera la respuesta final usando el contexto

Estructura del proyecto
rag-chatbot/
├── indexar.py → script de indexación (PDF → ChromaDB)
├── consultar.py → script de consulta (pregunta → respuesta)
├── manual_automatizacion.pdf → documento de prueba en español
├── .gitignore → excluye .venv, chroma_db, cache
└── README.md

Requisitos
Python 3.10+
Docker con Ollama corriendo en localhost:11434
Modelo llama3.2 descargado en Ollama

Cómo correrlo

# 1. Clonar y entrar al proyecto

git clone git@github.com:melendezfer/rag-chatbot.git
cd rag-chatbot

# 2. Crear entorno virtual e instalar dependencias

python3 -m venv .venv
source .venv/bin/activate
pip install chromadb pypdf sentence-transformers requests --break-system-packages

# 3. Verificar que Ollama tiene el modelo

docker exec -it ollama ollama list
docker exec -it ollama ollama pull llama3.2 # si no aparece

# 4. Indexar el PDF (genera la base vectorial)

python indexar.py

# 5. Consultar el chatbot

python consultar.py

Ejemplo de uso
Tu pregunta: que es ollama
Respuesta: Ollama es un servidor que permite ejecutar modelos
de lenguaje grande de forma local en el computador...

Tu pregunta: como se instala n8n con docker?
Respuesta: Se instala N8N con Docker utilizando el archivo
compose.yaml, que define el servicio N8N exponiendo el puerto
5678 y un volumen para persistir los datos...

Decisiones técnicas
ChromaDB como base vectorial — liviano, embebido, sin servidor externo
Fragmentación con solapamiento (50 caracteres) para no perder contexto entre chunks
n_resultados=3 en la búsqueda — se ajustó de 2 a 3 tras detectar que con 2 fragmentos a veces no se recuperaba la respuesta correcta
El prompt instruye explícitamente al modelo a no inventar información fuera del contexto
Próximas mejoras
Integrar con N8N como webhook (igual que agente-ia)
Soporte para múltiples PDFs y selección de fuente
Memoria de conversación entre preguntas
Interfaz web simple con FastAPI
