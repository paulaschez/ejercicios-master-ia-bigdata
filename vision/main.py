import cv2
import pytesseract
from PIL import Image
import numpy as np
import re
import pandas as pd


def main():

    pytesseract.pytesseract.tesseract_cmd = "/opt/homebrew/bin/tesseract" # Nota: Cambiar esta ruta según el sistema operativo (ej. C:\Program Files\Tesseract-OCR\tesseract.exe en Windows)

    img = cv2.imread("apollo 11 ascent timeline.webp")

    # Procesamiento de imagen

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    kernel1 = np.array([[0, -1, 0],
                   [-1, 5, -1],
                   [0, -1, 0]])
    sharp = cv2.filter2D(binary, -1, kernel1)
    kernel2 = np.ones((2,2), np.uint8)
    eroded = cv2.erode(sharp, kernel2, iterations=1)



    # Extracción datos columna 'TIME'
    img_time = eroded[170:1080,160:260]

    pil_time = Image.fromarray(img_time)
    lineas_time = pytesseract.image_to_string(pil_time).split()
    col_time = []

    # Formatear el resultado 
    for t in lineas_time:
        t = t.replace('°', ':')
        if re.match(r"[A-Z]+", t) or re.match(r"^\d{2}:\d{2}$", t):
            col_time.append(t)

    titulo_col_time = col_time.pop(0)


    # Extracción datos columna 'EVENTS' 
    img_event1 = eroded[277:1082,306:435] 
    img_event2 = sharp[219:1080, 438:780]

    pil_event1 = Image.fromarray(img_event1)
    pil_event2 = Image.fromarray(img_event2)


    # Formatear el resultado
    col_event1 = []
    col_event2 = []
    titulo_col_event = ""

    texto1 = pytesseract.image_to_string(pil_event1).split("\n")
    col_event1 = [t.replace('O', 'D').replace('ec', 'CC') for t in texto1 if t.strip() != ""]


    texto2 = pytesseract.image_to_string(pil_event2).split("\n")
    col_event2 = []
    titulo_col_event = ""

    for evento in texto2:
        evento = evento.replace('1', 'I')
        if evento.strip() == "":
            continue
        if evento == "EVENT":
            titulo_col_event = evento
            continue
        if evento == "INITIATE":
            if col_event2:
                col_event2[-1] += f", {evento}"
        else:
            col_event2.append(evento)
        
    col_event = [] 

    max_q_index = col_event1.index("MAX Q")
    for i, val in enumerate(col_event1):
        if val == "MAX Q":
            col_event.append(val)
        elif i < max_q_index:
            if i < len(col_event2):
                col_event.append(f"{val} {col_event2[i]}")
        else:
            if i - 1 < len(col_event2):
                col_event.append(f"{val} {col_event2[i-1]}")



    # Extracción datos columna 'REMARKS'

    img_remarks= sharp[219:750,930:1380]   
    pil_remarks = Image.fromarray(img_remarks)

    # Formatear el texto
    col_remarks = []
    lineas = [f for f in pytesseract.image_to_string(pil_remarks).split("\n") if f.strip() != ""]
    titulo_col_remarks = lineas.pop(0)
    col_remarks.append(" ".join(lineas[:3]))
    col_remarks.extend(lineas[3:])

    # Obtención datos en CSV
    df = pd.DataFrame({titulo_col_time: col_time,
                       titulo_col_event: col_event})
   
    # Como la columna de "REMARKS" no sigue un patrón, asignar cada elemento a la fila correcta
    df[titulo_col_remarks]= ""
    df.at[0, titulo_col_remarks] = col_remarks[0]
    df.at[7, titulo_col_remarks] = col_remarks[1]
    df.at[8, titulo_col_remarks] = col_remarks[2]
    df.at[10, titulo_col_remarks] = col_remarks[3]
    
    df.to_csv("extraccion_datos_ocr.csv", index=False)


   



   




    
    
if __name__ == "__main__":
    main()
