from pypdf import PdfReader
import chromadb

# 1. Leer el PDF y extraer todo el texto
reader = PdfReader("manual_automatizacion.pdf")
texto_completo = ""
for pagina in reader.pages:
    texto_completo += pagina.extract_text()

print(f"Texto extraído: {len(texto_completo)} caracteres")

# 2. Dividir el texto en fragmentos (chunks)
# Esto es necesario porque buscar en un solo bloque gigante no es preciso
def dividir_en_chunks(texto, tamano=500, solapamiento=50):
    chunks = []
    inicio = 0
    while inicio < len(texto):
        fin = inicio + tamano
        chunks.append(texto[inicio:fin])
        inicio += tamano - solapamiento
    return chunks

chunks = dividir_en_chunks(texto_completo)
print(f"Documento dividido en {len(chunks)} fragmentos")

# 3. Crear la base de datos vectorial (ChromaDB)
# Esto guarda los fragmentos en disco, en la carpeta ./chroma_db
cliente = chromadb.PersistentClient(path="./chroma_db")
coleccion = cliente.get_or_create_collection(name="manual_automatizacion")

# 4. Guardar cada fragmento en la base de datos
# ChromaDB genera automáticamente los embeddings (la "traducción" a números)
ids = [f"chunk_{i}" for i in range(len(chunks))]
coleccion.add(
    documents=chunks,
    ids=ids
)

print("Indexación completada. Los fragmentos quedaron guardados en ./chroma_db")