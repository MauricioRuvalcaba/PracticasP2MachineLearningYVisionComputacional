from tkinter import messagebox
import cv2
import easygui as vent

# Banderas (flags) lógicas para asegurar que cada imagen se guarde solo una vez
ib = False
ig = False
im = False
iq = False

# Interfaz gráfica: Abre una ventana para que el usuario seleccione la imagen a procesar
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                          default="", filetypes=["*.jpg"])

# cv2.imread: Carga la imagen seleccionada en memoria
img = cv2.imread(imagen)

# --- 1. Filtro Promedio (Blur) ---
# Suaviza la imagen promediando los píxeles en un área de 16x16. Elimina ruido general.
imgblur = cv2.blur(img, (16, 16))
cv2.namedWindow("VentanaBlur", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaBlur", imgblur)

# --- 2. Filtro Gaussiano (GaussianBlur) ---
# Utiliza una campana de Gauss (kernel 5x5, desviación 6) para un desenfoque más natural.
imgGaus = cv2.GaussianBlur(img, (5, 5), 6)
cv2.namedWindow("VentanaGaus", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaGaus", imgGaus)

# --- 3. Filtro de Mediana (MedianBlur) ---
# Toma el valor mediano de los píxeles vecinos. Excelente para ruido "sal y pimienta".
imgmedian = cv2.medianBlur(img, 5)
cv2.namedWindow("VentanaMedian", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaMedian", imgmedian)

# --- 4. Ecualización de Histograma (EqualizeHist) ---
# Primero, es obligatorio convertir la imagen a escala de grises.
imgris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# cv2.equalizeHist: Redistribuye las intensidades para maximizar el contraste global.
imgequa = cv2.equalizeHist(imgris)
cv2.namedWindow("VentanaEqua", cv2.WINDOW_NORMAL)
cv2.imshow("VentanaEqua", imgequa)

# Muestra la imagen original para tener un punto de comparación
cv2.namedWindow("Ventana", cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)

# --- Bucle de Interacción con el Usuario ---
while (True):
    # cv2.waitKey() pausa la ejecución esperando que el usuario presione una tecla
    key = cv2.waitKey()

    # Si presiona 'b' y la bandera 'ib' es Falsa (no se ha guardado aún)
    if key == ord("b") and ib == False:
        archivo = vent.filesavebox(msg="Guardar Imagen Blur", title="GuardarBlur",
                                   default="", filetypes=["*.jpg"])
        ib = True  # Actualiza la bandera para evitar guardados duplicados
        cv2.imwrite(archivo, imgblur)  # Guarda físicamente la imagen en el disco
        vent.msgbox(msg="Imagen Guardada", title="Correcto")
    elif key == ord("b") and ib == True:
        vent.msgbox(msg="La imagen ya se guardó", title="Error")

    # Lógica idéntica para el filtro Gaussiano (tecla 'g')
    if key == ord("g") and ig == False:
        archivo = vent.filesavebox(msg="Guardar Imagen Gauss", title="GuardarGauss",
                                   default="", filetypes=["*.jpg"])
        cv2.imwrite(archivo, imgGaus)
        vent.msgbox(msg="Imagen Guardada", title="Correcto")
        ig = True
    elif key == ord("g") and ig == True:
        vent.msgbox(msg="La imagen ya se guardó", title="Error")

    # Lógica idéntica para el filtro de Mediana (tecla 'm')
    if key == ord("m") and im == False:
        archivo = vent.filesavebox(msg="Guardar Imagen Median", title="GuardarMedian",
                                   default="", filetypes=["*.jpg"])
        cv2.imwrite(archivo, imgmedian)
        vent.msgbox(msg="Imagen Guardada", title="Correcto")
        im = True
    elif key == ord("m") and im == True:
        vent.msgbox(msg="La imagen ya se guardó", title="Error")

    # Lógica idéntica para la Ecualización (tecla 'e')
    if key == ord("e") and iq == False:
        archivo = vent.filesavebox(msg="Guardar Imagen Equa", title="GuardarEqua",
                                   default="", filetypes=["*.jpg"])
        cv2.imwrite(archivo, imgequa)
        vent.msgbox(msg="Imagen Guardada", title="Correcto")
        iq = True
    elif key == ord("e") and iq == True:
        vent.msgbox(msg="La imagen ya se guardó", title="Error")

    # Tecla 's' para salir del programa y romper el bucle
    if key == ord("s"):
        vent.msgbox(msg="Salir", title="Correcto")
        break

# Limpieza de memoria cerrando todas las ventanas creadas
cv2.waitKey()
cv2.destroyAllWindows()