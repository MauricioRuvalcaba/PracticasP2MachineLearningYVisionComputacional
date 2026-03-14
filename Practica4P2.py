import cv2
import easygui as vent
import numpy as np


# --- FUNCIÓN DE EXTRACCIÓN DEL CONTORNO PRINCIPAL ---
def encontrorContorno(img):
    # Carga la imagen y estandariza su tamaño a 600x600 píxeles
    img = cv2.imread(img)
    img = cv2.resize(img, (600, 600))

    # Preprocesamiento clásico: Grises -> Umbralización binaria -> Morfología de Cierre
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, valor = cv2.threshold(img, 240, 255, cv2.THRESH_BINARY)
    kernel = np.ones((3, 3), np.uint8)
    figura = cv2.morphologyEx(valor, cv2.MORPH_CLOSE, kernel)

    # Encuentra todos los contornos presentes en la imagen procesada
    contornos, _ = cv2.findContours(figura, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # Validación de seguridad: Si no se encontró ningún contorno, retorna None
    if len(contornos) == 0:
        return None, img

    # Extrae el contorno más grande de la lista basándose en su área.
    # Esto es ideal para enfocarse solo en el objeto principal e ignorar el ruido de fondo.
    contornoprincipal = max(contornos, key=cv2.contourArea)

    # Retorna el contorno principal encontrado y la imagen en escala de grises
    return contornoprincipal, img


# --- FLUJO PRINCIPAL ---
# 1. Carga de la primera imagen (Imagen de Referencia)
imagen1 = vent.fileopenbox(msg="Abrir Imagen 1", title="Abrir",
                           default="", filetypes=["*.jpg"])
# Llama a la función para extraer el contorno de la imagen 1
contorno1, img1 = encontrorContorno(imagen1)

# 2. Carga de la segunda imagen (Imagen a Comparar)
imagen2 = vent.fileopenbox(msg="Abrir Imagen 2", title="Abrir",
                           default="", filetypes=["*.jpg"])
# Llama a la función para extraer el contorno de la imagen 2
contorno2, img2 = encontrorContorno(imagen2)

# --- COMPARACIÓN MATEMÁTICA DE FORMAS ---
# Verifica que ambas imágenes tengan al menos un contorno válido
if contorno1 is None or contorno2 is None:
    print('Alguna imagen no encontró el contorno')
else:
    # cv2.matchShapes: Compara la similitud matemática entre dos contornos.
    # Utiliza un algoritmo basado en "Momentos de Hu", los cuales son invariantes 
    # a la escala, rotación y traslación.
    similtud = cv2.matchShapes(contorno1, contorno2, cv2.CONTOURS_MATCH_I1, 0)

    # Lógica de decisión: En cv2.matchShapes, un valor más cercano a 0 significa mayor similitud (0.0 = idénticos).
    # Si la diferencia es menor a 0.01, consideramos que es el mismo objeto.
    if similtud < 0.01:
        print('Los objetos son iguales')
    else:
        print('Los objetos no son iguales')

# --- VISUALIZACIÓN ---
cv2.namedWindow("Imagen1", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen1", img1)  # Muestra la primera imagen preprocesada
cv2.namedWindow("Imagen2", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen2", img2)  # Muestra la segunda imagen preprocesada
cv2.waitKey()
cv2.destroyAllWindows()