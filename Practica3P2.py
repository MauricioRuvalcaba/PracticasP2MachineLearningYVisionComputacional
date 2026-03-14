# Detección de objetos mediante su centro
# Análisis de diferentes contornos
# Cálculo de la matriz de momentos espaciales
import cv2
import easygui as vent
import numpy as np

# Interfaz para abrir la imagen
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                          default="", filetypes=["*.jpg"])

img = cv2.imread(imagen)
# Redimensionar la imagen a 600x600 para estandarizar el área de procesamiento
#img = cv2.resize(img, (600, 600))
copia = img.copy()

# --- PREPROCESAMIENTO ---
copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)
# Filtro de mediana para eliminar ruido (Nota para el estudiante: se calcula imgmedian,
# pero en la siguiente línea se procesa 'copia', por lo que el filtro no se aplica al final)
imgmedian = cv2.medianBlur(copia, 5)

# Binarización: Píxeles más claros que 240 se vuelven blancos (255)
_, valor = cv2.threshold(copia, 240, 255, cv2.THRESH_BINARY)

# Operación Morfológica de Cierre para rellenar huecos dentro de las figuras
kernel = np.ones((5, 5), np.uint8)
figura = cv2.morphologyEx(valor, cv2.MORPH_CLOSE, kernel)

# --- DETECCIÓN DE CONTORNOS ---
# RETR_TREE: Recupera todos los contornos y reconstruye una jerarquía completa
contornos, _ = cv2.findContours(figura, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

print(len(contornos))
lista = []

# --- ANÁLISIS POR MOMENTOS (CENTROIDES) ---
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])

    # Filtro de área de doble límite: Ignora basura muy pequeña (<1000)
    # y también ignora el contorno gigante que envuelve toda la imagen (>308801)
    if 1000 < area < 308801:
        lista.append(area)
        print(f'Area: {area}')

        # Dibuja los contornos válidos en la imagen 'copia' (en color azul)
        cv2.drawContours(copia, contornos, i, (255, 0, 0), 5)
        objeto = contornos[i]

        # cv2.moments: Extrae los promedios ponderados de las intensidades de los píxeles
        M = cv2.moments(objeto)

        # Validación matemática para evitar dividir por cero (si el área del objeto es 0)
        if M['m10'] != 0:
            # Fórmulas del centroide: Coordenadas (cx, cy)
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])

            # Dibuja un punto (círculo pequeño) exactamente en el centroide calculado
            img = cv2.circle(img, (cx, cy), radius=1, color=(0, 255, 255), thickness=1)
            # Dibuja el contorno sobre la imagen original a color
            cv2.drawContours(img, contornos, i, (255, 0, 0), 8)
            # Etiqueta cada objeto con la palabra "Centro" y el valor de su área
            img = cv2.putText(img, "Centro:" + str(area), (cx, cy), cv2.FONT_HERSHEY_SIMPLEX,
                              1, (0, 255, 0), 2, cv2.LINE_AA)

# Etiqueta global en la esquina superior izquierda con el total de objetos válidos
img = cv2.putText(img, "N. Objetos: " + str(len(lista)), (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                  1, (0, 255, 0), 2, cv2.LINE_AA)

# --- VISUALIZACIÓN ---
cv2.namedWindow("VentanaGris", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaGris", figura)  # Muestra la imagen binaria/morfológica
cv2.namedWindow("Ventana", cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)  # Muestra el resultado final con centroides

cv2.waitKey()
cv2.destroyAllWindows()