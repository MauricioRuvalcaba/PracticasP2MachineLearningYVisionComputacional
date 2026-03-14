import pyttsx3 # Librería para la síntesis de voz offline

# --- 1. INICIALIZACIÓN DEL MOTOR ---
# Crea una instancia del motor de texto a voz
voz = pyttsx3.init()

# --- 2. CONFIGURACIÓN DE PROPIEDADES ---
# Obtiene la lista de todas las voces instaladas en el sistema operativo del usuario
voces = voz.getProperty('voices')

# setProperty: Ajusta los parámetros del habla
# 'rate': Controla la velocidad de las palabras por minuto (150 es una velocidad natural)
voz.setProperty('rate', 150)

# 'volume': Controla el volumen.
# (Nota técnica: normalmente el rango va de 0.0 a 1.0, ponerlo en 10 asegura que esté al máximo)
voz.setProperty('volume', 10)

# 'voice': Selecciona el tipo de voz usando el índice de la lista.
# voces[1].id generalmente corresponde a una voz secundaria instalada (ej. voz femenina o en otro idioma)
voz.setProperty('voice', voces[1].id)

# --- 3. INTERACCIÓN CON EL USUARIO ---
# input(): Pausa el programa en la consola esperando que el usuario escriba un texto
hablar = input('Escribe la Palabra o Frase a decir: ')

# --- 4. EJECUCIÓN ---
# voz.say() encola el texto guardado en la variable 'hablar' para ser procesado
voz.say(hablar)

# runAndWait(): Comando bloqueante. Ejecuta todo el audio encolado y detiene
# el flujo del programa hasta que la computadora termine de hablar.
voz.runAndWait()