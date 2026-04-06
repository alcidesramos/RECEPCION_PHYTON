from comunicacion import Comunicacion_ARZ
from instrumentos import HorizontePro, BrujulaPro, GaugeAnalogoPro,GaugeHorizontalPro,GaugeVerticalPro,LedIndicadorPro,SwitchPro,SliderPro

import tkinter as tk

app = Comunicacion_ARZ(debug=False)
#inicio variables
voltios = 0.0
temperatura = 0.0
distancia = 0.0
app.root.geometry("1000x600")
app.root.minsize(900, 500)


main_frame = tk.Frame(app.root, bg="#121212")
main_frame.pack(fill="both", expand=True)

# Grid
#columnas
main_frame.columnconfigure(0, weight=1)
#filas
main_frame.rowconfigure(0, weight=1)


# DECODIFICO LA TRAMA
def procesar_trama(trama):
    global distancia, temperatura, voltios
    try:
        # Validar inicio y fin
        if "INI=" in trama and "*" in trama:
            
            # Extraer datos entre INI=y/y/y *
            datos = trama.split("INI=")[1].split("*")[0]
         
            # Separar por /
            valores = datos.split("/")
           
            # COLCOCAR CUANTOS ESPERA( 3 valores): LED / VAL / TEMP
            if len(valores) >= 3:
            
                # valores
                #voltios = float(valores[0])
                temperatura= float(valores[1])
                #distancia= float(valores[2])
                              
    except:
        pass


# LOOP

def actualizar():
    
    #actualiza variables

    trama = app.obtener_trama()

    if trama:
        print("Rx:", trama)
        procesar_trama(trama)
       

    app.root.after(20, actualizar)

actualizar()


# INICIAR
app.ejecutar()