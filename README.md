# Mi Primera IA Sarcástica en VS Code

Proyecto práctico para ejecutar un motor de IA conversacional conectado a la nube desde Visual Studio Code.

## Estructura del proyecto
- `main.py`: Código principal con la lógica del chat, personalidad y memoria.
- `requirements.txt`: Librerías necesarias (`google-genai` y `python-dotenv`).
- `.env`: Archivo seguro para guardar tu clave API sin exponerla en el código.
- `.gitignore`: Evita subir tu clave API o entorno virtual si usas GitHub.

## Pasos para ejecutar en VS Code

1. **Abre la carpeta** en Visual Studio Code (`Archivo > Abrir carpeta`).
2. **Configura tu clave API**: Abre el archivo `.env` y reemplaza `TU_API_KEY_AQUI` por tu clave real de Google AI Studio.
3. **Abre la terminal** en VS Code (`Ctrl + Ñ` o menú `Terminal > Nueva terminal`).
4. **Crea y activa un entorno virtual** (recomendado):
   - En Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - En Mac/Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
5. **Instala las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```
6. **Ejecuta tu IA**:
   ```bash
   python main.py
   ```
