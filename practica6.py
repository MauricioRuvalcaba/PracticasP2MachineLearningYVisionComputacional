import threading  # Librería esencial para ejecutar tareas en paralelo
import cv2
import pyttsx3
import datetime

# Se capturan los segundos actuales para generar un nombre de archivo único para cada video
hoy = datetime.datetime.now().second


# --- TAREA 1: SISTEMA DE SÍNTESIS DE VOZ ---
def hablar():
    voz = pyttsx3.init()
    voces = voz.getProperty('voices')
    voz.setProperty('rate', 150)
    voz.setProperty('volume', 1)
    voz.setProperty('voice', voces[2].id)
    voz.say("Grabación iniciada")

    # IMPORTANTE: runAndWait() pausa el flujo actual hasta que la voz termine de hablar.
    # Por eso es vital que esta función se ejecute en su propio hilo.
    voz.runAndWait()


# --- TAREA 2: CAPTURA Y ESCRITURA DE VIDEO ---
def grabar():
    # Inicializa la cámara web predeterminada (índice 0)
    camara = cv2.VideoCapture(0)

    # Configuración del objeto VideoWriter para guardar el archivo
    # Parámetros: Nombre, Códec (XVID), FPS (20.0), y Resolución (640x480)
    salida = cv2.VideoWriter('video' + str(hoy) + '.avi',
                             cv2.VideoWriter_fourcc(*'XVID'),
                             20.0, (640, 480))

    # Bucle infinito: Mantiene la cámara capturando frames continuamente
    while (camara.isOpened()):
        # Lee un frame de la cámara. 'f' es un booleano (True si la lectura fue exitosa)
        f, frame = camara.read()

        if f == True:
            # Invierte el frame horizontalmente (efecto espejo) para mayor naturalidad
            frame = cv2.flip(frame, 1)

            # Muestra el frame en una ventana
            cv2.imshow("Frame", frame)

            # Escribe el frame en el archivo .avi
            salida.write(frame)

            # Espera 1 milisegundo por iteración. Si el usuario presiona 'a', rompe el bucle
            key = cv2.waitKey(1)
            if key == ord('a'):
                break
        else:
            break

    # Liberación de recursos de hardware
    camara.release()
    salida.release()
    cv2.destroyAllWindows()


# --- GESTIÓN DE HILOS (THREADING) ---
# Se crean dos hilos independientes y se les asigna una función a cada uno
hilo = threading.Thread(target=hablar)
hilo2 = threading.Thread(target=grabar)

# .start() inicia la ejecución de ambos hilos de manera simultánea (paralela)
hilo.start()
hilo2.start()

# .join() obliga al programa principal a esperar a que ambos hilos terminen
# su tarea antes de finalizar por completo la ejecución del script.
hilo.join()
hilo2.join()