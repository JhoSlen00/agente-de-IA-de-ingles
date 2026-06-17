# Profesor de Inglés con IA

Asistente conversacional que actúa como profesor de inglés. Escucha tu voz, corrige tus errores gramaticales y hace preguntas para mantener la conversación, todo en inglés.

## Cómo funciona

1. El programa inicia y el profesor dice una frase de bienvenida en voz alta.
2. Escucha lo que dices por el micrófono.
3. Envía tu respuesta a Gemini AI, que corrige errores y hace una nueva pregunta.
4. La respuesta se reproduce en voz alta con texto a voz.
5. El ciclo se repite indefinidamente.

## Tecnologías usadas

- **Google Gemini 2.0 Flash** — genera las respuestas del profesor
- **SpeechRecognition** — captura y transcribe tu voz (Google Speech API)
- **pyttsx3** — convierte el texto del profesor a voz

## Requisitos

```
pip install google-genai speechrecognition pyttsx3 pyaudio
```

## Configuración

Abre `main.py` y reemplaza el valor de `GEMINI_API_KEY` con tu propia clave de la API de Google Gemini:

```python
GEMINI_API_KEY = "tu_clave_aqui"
```

Puedes obtener una clave en: https://aistudio.google.com/

## Uso

```bash
python main.py
```

Habla en inglés cuando el programa diga "Escuchando...". El profesor responderá, corregirá tus errores y hará una pregunta para continuar la conversación.
