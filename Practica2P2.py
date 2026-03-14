import cv2
import easygui as vent
import numpy as np

# Interfaz gráfica para seleccionar la imagen a analizar
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                          default="", filetypes=["*.jpg"])

# Carga la imagen original
img = cv2.imread(imagen)
# Se crea una copia para no alterar la imagen original durante el preprocesamiento
copia = img.copy()

# --- PREPROCESAMIENTO ---
# 1. Conversión a escala de grises (necesario para binarizar)
copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)

# 2. Suavizado gaussiano para eliminar ruido sutil antes de buscar bordes
copia = cv2.GaussianBlur(copia, (3, 3), 0)

# --- SEGMENTACIÓN Y BINARIZACIÓN ---
# 3. Umbralización (Thresholding): Convierte la imagen a blanco y negro puro.
# Los píxeles con intensidad mayor a 200 se vuelven blancos (255), el resto negros (0).
_, valor = cv2.threshold(copia, 200, 255, cv2.THRESH_BINARY)

# --- OPERACIONES MORFOLÓGICAS ---
# 4. Creación de un kernel (matriz de 3x3 llena de unos)
kernel = np.ones((3, 3), np.uint8)
# 5. Operación de Cierre (MORPH_CLOSE): Rellena pequeños agujeros negros dentro de los objetos blancos.
figura = cv2.morphologyEx(valor, cv2.MORPH_CLOSE, kernel)

# --- DETECCIÓN DE CARACTERÍSTICAS ---
# 6. Algoritmo Canny: Detecta los bordes de la imagen binarizada.
bordes = cv2.Canny(figura, 3, 3)

# 7. Búsqueda de Contornos: Encuentra las curvas que forman los bordes detectados.
# RETR_EXTERNAL indica que solo nos interesan los contornos exteriores de los objetos.
contornos, _ = cv2.findContours(bordes, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# --- FILTRADO Y ANÁLISIS ---
lista = []  # Lista para almacenar las áreas válidas

# Recorre todos los contornos encontrados
for i in range(len(contornos)):
    # Calcula el área del contorno actual en píxeles
    area = cv2.contourArea(contornos[i])

    # Filtro heurístico: Solo toma en cuenta objetos con un área mayor a 70 píxeles
    # Esto sirve para ignorar ruido residual o manchas diminutas
    if area > 70:
        print(area)  # Imprime el área en consola

        # Dibuja el contorno válido sobre la imagen original (color verde, grosor 2)
        cv2.drawContours(img, contornos, -1, (0, 255, 0), 2)
        lista.append(area)

# Muestra el total de objetos válidos encontrados
print(f'Los objetos de la lista son: {len(lista)}')

# --- VISUALIZACIÓN ---
# Muestra las diferentes etapas del procesamiento para comparar
cv2.namedWindow("Canny", cv2.WINDOW_NORMAL)
cv2.imshow("Canny", bordes)  # Muestra los bordes detectados
cv2.namedWindow("VentanaGris", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaGris", copia)  # Muestra la imagen en grises suavizada
cv2.namedWindow("Ventana", cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)  # Muestra la imagen final con los contornos dibujados
cv2.waitKey()
cv2.destroyAllWindows()