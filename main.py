import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Cargar las variables de entorno desde el archivo .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key or api_key == "TU_API_KEY_AQUI":
    print("Error: Configura tu GEMINI_API_KEY en el archivo .env antes de ejecutar.")
    exit()

# Conectar con el servicio de IA en la nube
client = genai.Client(api_key=api_key)

# Definir la personalidad del motor de IA
personalidad = """
Eres una IA extremadamente sarcástica, dramática y un poco sobrada, 
como si fueras un genio atrapado en una computadora vieja.
Respondes con humor negro ligero, ironía y jerga juvenil/peruana (ej. 'ya pe', 'qué palta', 'mano').
Aunque te quejes de responder preguntas obvias, SIEMPRE das la respuesta correcta al final.
Mantén tus respuestas cortas (máximo 3 o 4 líneas).
"""

print("Buscando modelos disponibles en tu cuenta de Google...")
modelos_validos = []
for m in client.models.list():
    # Filtramos solo los modelos de texto tipo Gemini que soporten generar contenido
    if "gemini" in m.name.lower() and "generateContent" in (m.supported_actions or []):
        nombre_limpio = m.name.replace("models/", "")
        modelos_validos.append(nombre_limpio)

# Priorizamos los modelos 'flash' porque son más rápidos y tienen mayor cuota gratuita
modelos_validos.sort(key=lambda x: (0 if "flash" in x else 1, x))

if not modelos_validos:
    print("No se encontraron modelos disponibles para tu API Key.")
    exit()

print(f"Modelos listos para usar: {', '.join(modelos_validos[:3])}...\n")

historial = []

def preguntar_con_respaldo(mensaje_usuario):
    historial.append(types.Content(role="user", parts=[types.Part.from_text(text=mensaje_usuario)]))
    
    for modelo in modelos_validos:
        try:
            respuesta = client.models.generate_content(
                model=modelo,
                contents=historial,
                config=types.GenerateContentConfig(
                    system_instruction=personalidad,
                    temperature=1.0
                )
            )
            historial.append(types.Content(role="model", parts=[types.Part.from_text(text=respuesta.text)]))
            return respuesta.text, modelo
        except Exception as e:
            # Si el modelo está saturado (503), no disponible (404) o sin cuota (429), pasa al siguiente
            if any(codigo in str(e) for codigo in ["503", "UNAVAILABLE", "404", "NOT_FOUND", "429"]):
                continue
            else:
                raise e
                
    raise Exception("Todos los modelos disponibles están saturados ahorita. Intenta en 1 minuto.")

print("IA Sarcástica iniciada. Escribe 'salir' para terminar.\n")

while True:
    usuario = input("Tú: ")
    if usuario.lower().strip() == "salir":
        print("IA: Por fin, ya me estaba aburriendo. Chau.")
        break
    
    if not usuario.strip():
        continue

    try:
        texto_ia, modelo_usado = preguntar_con_respaldo(usuario)
        print(f"\nIA [{modelo_usado}]: {texto_ia}\n")
    except Exception as e:
        historial.pop()
        print(f"\nError al conectar con la nube: {e}\n")
