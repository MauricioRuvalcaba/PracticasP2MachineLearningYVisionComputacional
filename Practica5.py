import cv2
import easygui as vent
import numpy as np


# --- FUNCIÓN DE EXTRACCIÓN DE CARACTERÍSTICAS (SIFT) ---
def extraercaracteristicas(imagen):
    # Carga, redimensiona y convierte a escala de grises
    img = cv2.imread(imagen)
    img = cv2.resize(img, (600, 600))
    copia = img.copy()
    copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)

    # Inicializa el detector SIFT (Scale-Invariant Feature Transform)
    # nfeatures=150 limita la búsqueda a los 150 puntos más fuertes/relevantes
    sift = cv2.SIFT_create(nfeatures=150)

    # detectAndCompute extrae dos variables fundamentales:
    # pr (Keypoints): Coordenadas exactas (x,y) de los puntos de interés.
    # d (Descriptores): Matrices matemáticas que describen cómo se ve el entorno de cada punto.
    pr, d = sift.detectAndCompute(copia, None)

    return img, pr, d


# --- FUNCIÓN DE EMPAREJAMIENTO (MATCHING) ---
def compararImagenes(pr, d, pr2, d2):
    # Inicializa el emparejador de "Fuerza Bruta" (Brute-Force Matcher)
    bf = cv2.BFMatcher()

    # knnMatch compara cada descriptor de la imagen 1 con TODOS los de la imagen 2.
    # k=2 le pide que devuelva las 2 mejores coincidencias para cada punto analizado.
    considencias = bf.knnMatch(d, d2, k=2)
    caracteristicas = []

    # --- Prueba de Radio de Lowe (Lowe's Ratio Test) ---
    for a in considencias:
        # Verifica que efectivamente se encontraron 2 coincidencias para comparar
        if len(a) == 2:
            c, b = a  # 'c' es la mejor coincidencia, 'b' es la segunda mejor

            # Si la mejor coincidencia (c) es significativamente más cercana (menor al 60% de distancia)
            # que la segunda mejor (b), entonces es un punto único y confiable. Se guarda.
            if c.distance < 0.6 * b.distance:
                caracteristicas.append(c)

    # Calcula el índice de similitud basado en el número de puntos que pasaron la prueba
    if max(len(pr), len(pr2)) > 0:
        similitud = len(caracteristicas) / min(len(pr), len(pr2))
    else:
        similitud = 0

    return caracteristicas, similitud


# --- FLUJO PRINCIPAL ---
# Carga de imágenes y extracción de sus respectivos puntos SIFT
imagen = vent.fileopenbox(msg="Abrir Imagen 1", title="Abrir", default="", filetypes=["*.jpg"])
img, pr, d = extraercaracteristicas(imagen)

imagen2 = vent.fileopenbox(msg="Abrir Imagen 2", title="Abrir", default="", filetypes=["*.jpg"])
img2, pr2, d2 = extraercaracteristicas(imagen2)

# --- COMPARACIÓN Y DECISIÓN ---
if img is None or img2 is None:
    print("Error al cargar la imagen")
else:
    # Llama a la función de emparejamiento con los puntos y descriptores de ambas imágenes
    caracteristicas, similtud = compararImagenes(pr, d, pr2, d2)

    # Imprime estadísticas del proceso en la consola
    print("Puntos de referencia Imagen 1:", len(pr))
    print("Puntos de referencia Imagen 2:", len(pr2))
    print("Características únicas encontradas:", len(caracteristicas))
    print("Índice de similitud:", similtud)

    # Dibuja líneas visuales conectando los puntos que hicieron "match" entre ambas fotos
    resultado = cv2.drawMatches(img, pr, img2, pr2, caracteristicas, None,
                                flags=cv2.DRAW_MATCHES_FLAGS_NOT_DRAW_SINGLE_POINTS)

    # Lógica de decisión: Se requiere más de un 50% de similitud y más de 30 puntos robustos
    # para considerar que es exactamente el mismo objeto.
    if similtud > 0.5 and len(caracteristicas) > 30:
        print("Son el mismo objeto")
    else:
        print("No son la misma imagen")

# --- VISUALIZACIÓN ---
cv2.namedWindow("Resultado", cv2.WINDOW_NORMAL)
cv2.imshow("Resultado", resultado)  # Muestra el mapa de líneas de coincidencia
cv2.namedWindow("Imagen1", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen1", img)
cv2.namedWindow("Imagen2", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen2", img2)

cv2.waitKey()
cv2.destroyAllWindows()