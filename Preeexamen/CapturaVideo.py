import cv2
import numpy as np
import imutils # Librería auxiliar que facilita el manejo de contornos
import pyttsx3 # Librería para la síntesis de voz

"""
************** PARTE 1: ADQUISICIÓN DE DATOS (CAPTURA DE VIDEO) **************
Esta sección (comentada) toma un video pregrabado (VideoP.mp4) y permite al usuario 
pausarlo y guardar fotogramas específicos como imágenes (img1.jpg a img5.jpg) 
utilizando teclas específicas ('m', 'l', 'h', 'j', 'k').
"""
"""**************PARTE 1************************"""

"""videoReal = "VideoP.mp4"
video = cv2.VideoCapture(videoReal)
fps = video.get(cv2.CAP_PROP_FPS)
tiempo = int(500/ fps)
video.set(cv2.CAP_PROP_FRAME_WIDTH, 400)
video.set(cv2.CAP_PROP_FRAME_HEIGHT, 300)
while True:
    f, frame = video.read()
    if f:

        cv2.namedWindow("Video", cv2.WINDOW_NORMAL)
        cv2.imshow("Video", frame)

        # Esperar 'tiempo' milisegundos por entrada de teclado
        # Si usuario presiona 'a', salir del video
        key = cv2.waitKey(tiempo)
        if key & 0xFF == ord('a'):
            print("Video pausado por usuario")
            break
        if key & 0xFF == ord('m'):
            nombre = "img1" + ".jpg"
            cv2.imwrite(nombre, frame)
            break
        if key & 0xFF == ord('l'):
            nombre = "img2" + ".jpg"
            cv2.imwrite(nombre, frame)
            break
        if key & 0xFF == ord('h'):
            nombre = "img3" + ".jpg"
            cv2.imwrite(nombre, frame)
            continue
        if key & 0xFF == ord('j'):
            nombre = "img4" + ".jpg"
            cv2.imwrite(nombre, frame)
            continue
        if key & 0xFF == ord('k'):
            nombre = "img5" + ".jpg"
            cv2.imwrite(nombre, frame)
            continue
    else:
        # f == False: fin del video o error en lectura
        print("Fin del video")
        break"""
"""
************** PARTE 2: PROCESAMIENTO EN LOTE Y PANEL DE CONTROL **************
"""

# --- 1. CONFIGURACIÓN DEL MOTOR DE VOZ ---
engine = pyttsx3.init()
voces = engine.getProperty('voices')
engine.setProperty('voice', voces[3].id) # Selección de voz

# Lista con las rutas de las imágenes capturadas en la Parte 1
rutas_imagenes = ['img1.jpg', 'img2.jpg', 'img3.jpg', 'img4.jpg', 'img5.jpg']

# --- 2. FUNCIÓN DE PROCESAMIENTO Y CONTEO ---
def contar_objetos_y_dibujar(imagen):
    # Preprocesamiento clásico: Grises -> Desenfoque -> Bordes Canny
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    desenfoque = cv2.GaussianBlur(gris, (7, 7), 0)
    bordes = cv2.Canny(desenfoque, 50, 250)

    # Novedad: Dilatación. Engrosa los bordes detectados para cerrar figuras discontinuas
    kernel = np.ones((3, 3), np.uint8)
    bordes = cv2.dilate(bordes, kernel, iterations=1)

    # Encuentra los contornos usando una función optimizada de imutils
    contornos = cv2.findContours(bordes.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    contornos = imutils.grab_contours(contornos)

    objetos_validos = 0
    # Bucle para filtrar los objetos reales del ruido
    for c in contornos:
        area = cv2.contourArea(c)
        # FILTRO DE ÁREA: Solo cuenta manchas mayores a 500 píxeles
        if area > 500:
            # Dibuja el contorno válido en color ROJO (B=0, G=0, R=255)
            cv2.drawContours(imagen, [c], -1, (0, 0, 255), 2)
            objetos_validos += 1

    return objetos_validos

# --- 3. ANÁLISIS EN LOTE (BATCH PROCESSING) ---
ventanas_a_mostrar = []
texto_para_voz = ""

# Itera automáticamente sobre las 5 imágenes guardadas
for i, ruta in enumerate(rutas_imagenes):
    img = cv2.imread(ruta)

    if img is None:
        print(f"Error: No se encontró la imagen '{ruta}'.")
        continue

    # Llama a la función matemática para contar y dibujar
    cantidad = contar_objetos_y_dibujar(img)

    # Lógica de Anotación: Imprime el conteo directamente en la imagen
    if i < 4:
        texto = f"Objetos: {cantidad}"
        cv2.putText(img, texto, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 0), 2)
        ventanas_a_mostrar.append((f"Ventana {i + 1}", img))
    elif i == 4: # Configuración especial para la última imagen
        texto = f"Objetos: {cantidad} (Voz)"
        cv2.putText(img, texto, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        ventanas_a_mostrar.append((f"Ventana {i + 1} - Voz", img))
        # Prepara el texto dinámico que leerá el motor de voz
        texto_para_voz = f"En la quinta imagen se detectaron {cantidad} objetos."

# --- 4. DISEÑO DE INTERFAZ MULTI-VENTANA (PANEL DE CONTROL) ---
# Matriz de coordenadas (x, y) para organizar las ventanas en la pantalla
posiciones = [
    (0, 0),    # Fila 1, Columna 1
    (450, 0),  # Fila 1, Columna 2
    (900, 0),  # Fila 1, Columna 3
    (0, 350),  # Fila 2, Columna 1
    (450, 350) # Fila 2, Columna 2
]

# Bucle para renderizar y posicionar cada ventana
for index, (nombre_ventana, imagen) in enumerate(ventanas_a_mostrar):
    # Redimensiona las imágenes a un tamaño miniatura uniforme
    imagen_pequena = cv2.resize(imagen, (400, 300))
    cv2.imshow(nombre_ventana, imagen_pequena)

    # cv2.moveWindow: Ordena las ventanas en la pantalla basándose en las coordenadas X, Y
    x, y = posiciones[index]
    cv2.moveWindow(nombre_ventana, x, y)

cv2.waitKey(1)

# --- 5. RETROALIMENTACIÓN DE VOZ ---
# Si se procesó la imagen 5 y hay texto, la computadora lo lee en voz alta
if texto_para_voz != "":
    engine.say(texto_para_voz)
    engine.runAndWait()

# Pausa final esperando que el usuario presione una tecla para cerrar el sistema
cv2.waitKey(0)
cv2.destroyAllWindows()