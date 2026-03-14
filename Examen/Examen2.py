import cv2
import imutils
import pyttsx3
import easygui as vent
import numpy as np
import  datetime
hoy = datetime.datetime.now().second

voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate', 150)
voz.setProperty('volume', 10)
voz.setProperty('voice',voces[3].id)
voz.say('Mauricio Antonio Ruvalcaba de la Rosa')
voz.runAndWait()




# Parte 1 Seleccioon Imagen
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="", filetypes=["*.jpg"])


# Parte 2 Preprocesamiento de imagen
#img = cv2.resize(imagen, (600,600))
img = cv2.imread(imagen)
copia = img.copy()
copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)
imgmedian = cv2.medianBlur(copia,5) # Se aplica a diferentes imagenes
_, valor = cv2.threshold(copia, 240, 255, cv2.THRESH_BINARY)
kernel = np.ones((3, 3), np.uint8)
figura = cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
bordes = cv2.Canny(imgmedian, 50, 250)
contornos, _ = cv2.findContours(figura,
                                cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

lista = []
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    if 1000 < area < 308801:
        lista.append(area)
        print(f'Area: {area}')
        cv2.drawContours(copia, contornos, i, (255, 0, 0), 5)
        objeto = contornos[i]
        M = cv2.moments(objeto)
        if M['m10'] != 0:
            cx = int(M['m10']/M['m00'])
            cy = int(M['m01']/M['m00'])
            img = cv2.circle(img,(cx,cy),radius=1, color=(0,255,255),thickness=1)
            cv2.drawContours(img, contornos, i, (255, 0, 0), 8)
            img = cv2.putText(img, "Centro:"+str(area),(cx,cy),cv2.FONT_HERSHEY_SIMPLEX,
                              1,(0, 255, 0)
                              ,2,cv2.LINE_AA)

img = cv2.putText(img, "N. Objetos: "+str(len(lista)),(50,50),cv2.FONT_HERSHEY_SIMPLEX,
                   1,(0, 255, 0)
                              ,2,cv2.LINE_AA)


cv2.namedWindow("Imagen", cv2.WINDOW_NORMAL)
cv2.imshow("Imagen", img)
cv2.namedWindow("Bordes", cv2.WINDOW_NORMAL)
cv2.imshow("Bordes", bordes)
cv2.namedWindow("Gris", cv2.WINDOW_NORMAL)
cv2.imshow("Gris", figura)
cv2.namedWindow("blur", cv2.WINDOW_NORMAL)
cv2.imshow("blur", imgmedian)
voz.say("Los objetos detectados")
voz.say(len(lista))
voz.runAndWait()
while (True):
    key = cv2.waitKey()
    if key == ord("g"):
        nombre = "cantidad" + ".jpg"
        cv2.imwrite(nombre, img)
        break


"""camara = cv2.VideoCapture(0)
salida = cv2.VideoWriter('video.' + str(hoy) + 'avi',
                         cv2.VideoWriter_fourcc(*'XVID'),
                         20.0,(600,400))"""

"""camara.release()
salida.release()"""
cv2.waitKey(0)
cv2.destroyAllWindows()