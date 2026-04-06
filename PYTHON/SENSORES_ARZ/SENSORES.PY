from comunicacion import Comunicacion_ARZ
from instrumentos import HorizontePro, BrujulaPro, GaugeAnalogoPro,GaugeHorizontalPro,GaugeVerticalPro,LedIndicadorPro,SwitchPro,SliderPro

import tkinter as tk

app = Comunicacion_ARZ(debug=False)
#inicio variables
voltios = 0.0
temperatura = 0.0
distancia = 0.0
led1=0
pitch=0
roll=0

app.root.geometry("1000x600")
app.root.minsize(900, 500)



main_frame = tk.Frame(app.root, bg="#121212")
main_frame.pack(fill="both", expand=True)

# Grid
#columnas
main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)
main_frame.columnconfigure(2, weight=1)
main_frame.columnconfigure(3, weight=1)
main_frame.columnconfigure(2, weight=1)
#filas
main_frame.rowconfigure(0, weight=1)


#  mis objetos
# GAUGE ANALOGO (0-4)
voltaje_gauge = GaugeAnalogoPro(
    main_frame,
    label="Voltaje",
    min_val=0,
    max_val=4,
    unit="v"
)
voltaje_gauge.grid(row=0, column=0, padx=20, pady=20)
voltaje_gauge.actualizar(0)


# TERMÓMETRO (GAUGE VERTICAL)
temp_gauge = GaugeVerticalPro(
    main_frame,
    label="TEMP",
    min_val=0,
    max_val=100,
    unit="°C"
)
temp_gauge.grid(row=0, column=1, padx=20, pady=20)
temp_gauge.actualizar(0)

# DISTANCIA (GAUGE HORIOZNTAL)
DISTANCIA_GAUGE = GaugeHorizontalPro(
    main_frame,
    label="METROS",
    min_val=0,
    max_val=500,
    unit="M"
)
DISTANCIA_GAUGE.grid(row=0, column=2, padx=20, pady=20)
DISTANCIA_GAUGE.actualizar(0)

led = LedIndicadorPro(main_frame, label="LED")
led.grid(row=0, column=3, padx=20, pady=20)
led.actualizar(False, "green")  # apagado inicial

horizonte = HorizontePro(main_frame, size=250)
horizonte.grid(row=0, column=4, padx=20, pady=20)
horizonte.actualizar(0,0);


# DECODIFICO LA TRAMA
def procesar_trama(trama):
    global distancia, temperatura, voltios,led1,pitch,roll
    try:
        # Validar inicio y fin
        if "INI=" in trama and "*" in trama:
            
            # Extraer datos entre INI=y/y/y *
            datos = trama.split("INI=")[1].split("*")[0]
         
            # Separar por /
            valores = datos.split("/")
           
            # COLCOCAR CUANTOS ESPERA( 3 valores): LED / VAL / TEMP
            if len(valores) >= 6:
            
                # valores
                voltios = float(valores[0])
                temperatura= float(valores[1])
                distancia= float(valores[2])
                led1=int(valores[3])  
                pitch=float(valores[4])
                roll=float(valores[5])            
    except:
        pass


# LOOP

def actualizar():
    
    #actualiza variables
    voltaje_gauge.actualizar(voltios)
    temp_gauge.actualizar(temperatura)
    DISTANCIA_GAUGE.actualizar(distancia);
    led.actualizar(led1,"green")
    horizonte.actualizar(pitch,roll);

    trama = app.obtener_trama()

    if trama:
        print("Rx:", trama)
        procesar_trama(trama)
       

    app.root.after(20, actualizar)

actualizar()


# INICIAR
app.ejecutar()