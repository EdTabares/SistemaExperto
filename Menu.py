import tkinter as tk
from tkinter import ttk
from ApartadoBateria import abrir_ventana_diagnostico_Bateria 
from ApartadoIluminacion import abrir_ventana_diagnostico_Iluminacion
from ApartadoEncendido import abrir_ventana_diagnostico_Encendido
from Apartadodifuso import abrir_ventana_diagnostico_Sistemacarga



def abrir_ventana_Bateria():
    ventana.withdraw()  
    abrir_ventana_diagnostico_Bateria(ventana)
    
def abrir_ventana_Ilumicacion():
    ventana.withdraw()  
    abrir_ventana_diagnostico_Iluminacion(ventana)
    
def abrir_ventana_Encendido():
    ventana.withdraw()  
    abrir_ventana_diagnostico_Encendido(ventana)
    
def abrir_ventana_Sistemacarga():
    ventana.withdraw()  
    abrir_ventana_diagnostico_Sistemacarga(ventana)    
    
def cerrar_ventana():
    ventana.destroy()     

# Función para verificar la selección y abrir una nueva ventana
def mostrar_seleccion():
    
    if Fallas_var.get() == "Problemas de bateria":
        abrir_ventana_Bateria()
    if Fallas_var.get() == "Problemas de iluminacion":
        abrir_ventana_Ilumicacion()
    if Fallas_var.get() == "Problemas de encendido":
        abrir_ventana_Encendido()
    if Fallas_var.get() == "Problemas de carga":
        abrir_ventana_Sistemacarga()            
        
   
# Crear ventana principal
ventana = tk.Tk()
ventana.title("Sistema experto de fallas electricas en vehículos")
ventana.geometry("700x400")

# Etiquetas de la ventana
tk.Label(ventana, text="Sistema experto en fallas electricas en vehículos", font=("Arial Black", 17)).pack(pady=40 )
tk.Label(ventana, text="Selecciona el área en donde se presenta la falla:", font=("Arial ", 14)).pack(pady=5)

# Menu desplegable
Fallas = ["Problemas de bateria", "Problemas de iluminacion", "Problemas de encendido","Problemas de carga" ]
Fallas_var = tk.StringVar(value=Fallas[0])  
menu_Fallas = ttk.Combobox(ventana, values=Fallas, textvariable=Fallas_var, font=("Arial ", 12))
menu_Fallas.pack(pady=10)

# Botón para mostrar selección
boton = tk.Button(ventana, text="Avanzar", command=mostrar_seleccion, font=("Arial ", 13))
boton.pack(pady=20)

# Cerrar ventana
btn_cerrar = tk.Button(ventana, text="Cerrar", font=("Arial Black", 12), bg="red", fg="white", command=cerrar_ventana)
btn_cerrar.pack(pady=20)

ventana.mainloop()