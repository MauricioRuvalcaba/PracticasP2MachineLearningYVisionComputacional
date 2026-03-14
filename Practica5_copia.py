import cv2
import easygui as vent
import numpy as np
import pyttsx3  # Biblioteca para síntesis de voz offline (Text-to-Speech)

# --- 1. CONFIGURACIÓN DEL MOTOR DE VOZ ---
voz = pyttsx3.init()  # Inicializa el motor de texto a voz
voces = voz.getProperty('voices')  # Obtiene la lista de voces instaladas en el sistema
velocidad = voz.setProperty('rate', 150)  # Ajusta la velocidad de lectura (palabras por minuto)
volumen = voz.setProperty('volume', 1.0)  # Ajusta el volumen al máximo
voz.setProperty('voice', voces[2].id)  # Selecciona el índice de la voz (ej. voz en español)


# --- 2. FUNCIONES DE VISIÓN COMPUTACIONAL (SIFT) ---
# (La lógica de extracción y comparación matemática se mantiene idéntica a la práctica anterior)
def extraerCaracteristicas(imagen):
    img = cv2.imread(imagen)
    img = cv2.resize(img, (600, 600))
    copia = img.copy()
    copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create(nfeatures=150)
    pr, d = sift.detectAndCompute(copia, None)
    return img, pr, d


def compararimgenes(pr, d, pr2, d2):
    bf = cv2.BFMatcher()
    concidencias = bf.knnMatch(d, d2, k=2)
    caracteristicas = []
    for a in concidencias:
        if len(a) == 2:
            c, b = a
            if c.distance < 0.6 * b.distance:
                caracteristicas.append(c)

    if max(len(pr), len(pr2)) > 0:
        similitud = len(caracteristicas) / min(len(pr), len(pr2))
    else:
        similitud = 0
    return similitud, caracteristicas


# --- 3. FLUJO PRINCIPAL Y CARGA DE IMÁGENES ---
imagen1 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
img, pr, d = extraerCaracteristicas(imagen1)

imagen2 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
img2, pr2, d2 = extraerCaracteristicas(imagen2)

# --- 4. TOMA DE DECISIONES Y RETROALIMENTACIÓN POR VOZ ---
if img is None or img2 is None:
    print("Error al Cargar")
else:
    similitud, caracteristicas = compararimgenes(pr, d, pr2, d2)

    # Imprime resultados en la consola (útil para el programador)
    print("Puntos de referencia de la imagen 1", len(pr))
    print("Puntos de referencia de la imagen 2", len(pr2))
    print("Caracteristicas encontradas", len(caracteristicas))
    print("Similitud", similitud)

    # Encola los mensajes de voz
    voz.say('Los objetos tienen ')
    sim = round(similitud, 2)  # Redondea los decimales para que la voz suene natural
    voz.say(sim)
    voz.say(" por ciento de similitud")

    resultado = cv2.drawMatches(img, pr, img2, pr2, caracteristicas, None,
                                flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)

    # Evaluación final
    if similitud > 0.5 and len(caracteristicas) > 30:
        print("es la misma imagen")
        voz.say("es la misma imagen")
    else:
        print("no es la misma imagen")
        voz.say("no es la misma imagen")

    # COMANDO CRÍTICO: Ejecuta todo el audio encolado.
    # El programa se pausa en esta línea hasta que la computadora termina de hablar.
    voz.runAndWait()

# --- 5. ANOTACIONES EN PANTALLA (Código modular en reserva) ---
"""
# Excelente práctica de programación: crear una función para evitar repetir cv2.putText
def escribir_texto(imagen, texto, y):
    cv2.putText(imagen, texto, (10, y), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

texto_resultado = "Iguales" if similitud == 1.0 else "Diferentes"

escribir_texto(img, "C: " + str(len(caracteristicas)), 40)
escribir_texto(img, "PR: " + str(len(pr)), 80)
escribir_texto(img, "S: " + str(round(similitud, 2)), 120)
escribir_texto(img, "M: " + texto_resultado, 160)
...
"""

# --- 6. VISUALIZACIÓN ---
cv2.namedWindow('Imagen1', cv2.WINDOW_NORMAL)
cv2.imshow('Imagen1', img)
cv2.namedWindow('Imagen2', cv2.WINDOW_NORMAL)
cv2.imshow('Imagen2', img2)
cv2.namedWindow('Resultado', cv2.WINDOW_NORMAL)
cv2.imshow('Resultado', resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()