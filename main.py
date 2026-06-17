from google import genai
import speech_recognition as sr
import pyttsx3

GEMINI_API_KEY = ""

cliente = genai.Client(api_key=GEMINI_API_KEY)



voz = pyttsx3.init()
microfono = sr.Recognizer()

def escuchar():
    with sr.Microphone() as fuente:
        print("Escuchando...")
        audio = microfono.listen(fuente)


    texto = microfono.recognize_google(audio, language="en-US")
    return texto

def hablar(texto):
    voz.say(texto)
    voz.runAndWait()

def profesor():
    historial = []

    bienvenida = "hello! I'm your english teacher. let's practice! Tell me, what did you do today?"
    print(f"profesor: {bienvenida}")
    hablar(bienvenida)

    while True:
        texto = escuchar()
        print(f"Tu: {texto}")

        historial.append(texto)

        prompt = f"""Eres un prfosor de ingles.
        El estudiante dijo: :"{texto}" 
        -corrige sus errores si lo hay 
        -hazle una prenta para continuar la conversacion
        -habla SOLO en ingles"""

        respuesta = cliente.models.generate_content(
    model='gemini-2.0-flash',
    contents=prompt)
        print(f"profesor: {respuesta.text}")
        hablar(respuesta.text)

profesor()    