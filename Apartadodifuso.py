
import tkinter as tk
import numpy as np
from tkinter import ttk
import skfuzzy as fuzz
from skfuzzy import control as ctrl
from tkinter import messagebox
import re

def abrir_ventana_diagnostico_Sistemacarga(ventana_principal):  
    root = tk.Toplevel()  
    root.title(" Diagnóstico de Bateria")
    root.geometry("1000x700")
    
    
    
    def volver():
        root.destroy()  
        ventana_principal.deiconify()
        
    
        
        
    def validar_entrada1(texto):
        """Función para validar que la entrada sea un número entre 0 y 16."""
        if texto == "":  # Permitir que el campo esté vacío
            return True
        if re.fullmatch(r"^(?:\d{1,2}|\d{1,2}\.\d?)$", texto):  # Permite enteros o decimales con un solo decimal
            try:
                valor = float(texto)
                return 0 <= valor <= 16  
            except ValueError:
                return False
        return False  
    
    
    def validar_entrada2(texto):
        """Función para validar que la entrada sea un número entre 0 y 70."""
        if texto == "":  
            return True
        if re.fullmatch(r"^(?:\d{1,2}|\d{1,2}\.\d?)$", texto):  
            try:
                valor = float(texto)
                return 0 <= valor <= 70  
            except ValueError:
                return False
        return False   

    def enviar():
        """Función que obtiene los valores y los muestra en un mensaje."""
        Vvoltaje =float( entrada1.get())
        Vcorriente =float( entrada2.get())
        if Vvoltaje and Vcorriente:
            carga.input['Voltaje'] = Vvoltaje
            carga.input['Corriente'] = Vcorriente
            carga.compute()
            resultado=carga.output['Estado']
            
            #Calculo detallado
            Voltajebajo = fuzz.interp_membership(voltaje.universe, voltaje['bajo'].mf, Vvoltaje)
            Voltajemedio = fuzz.interp_membership(voltaje.universe, voltaje['medio'].mf, Vvoltaje)
            Voltajenormal = fuzz.interp_membership(voltaje.universe, voltaje['normal'].mf, Vvoltaje)
            Corrientebaja = fuzz.interp_membership(corriente.universe, corriente['baja'].mf, Vcorriente)
            Corrientemedia = fuzz.interp_membership(corriente.universe, corriente['media'].mf, Vcorriente)
            Corrientenormal = fuzz.interp_membership(corriente.universe, corriente['normal'].mf, Vcorriente)
            
            #Reglas
            activeRegla1 = np.fmax(Voltajebajo, 0 )
            activeRegla2 = np.fmin(Voltajemedio, Corrientebaja )
            activeRegla3 = np.fmin(Voltajemedio, Corrientemedia )
            activeRegla4 = np.fmin(Voltajemedio, Corrientenormal)
            activeRegla5 = np.fmin(Voltajenormal, Corrientebaja)
            activeRegla6 = np.fmin(Voltajenormal, Corrientemedia)
            activeRegla7 = np.fmin(Voltajenormal, Corrientenormal )

            
            #Resultado en porcentaje
            resporcdef = max(activeRegla1,activeRegla2,activeRegla5) * 100
            resporcacep = max(activeRegla6, activeRegla3, activeRegla4 )* 100
            resporcopt = activeRegla7 * 100
            
            #Condicion para mostrar el mensaje de recomendacion
            if resultado  < 50:    
                recomendacion =  "Sistema  en mal estado. Verifica las conexiones, revisa la batería."
            if resultado  >= 50 and resultado < 80:
                recomendacion = "Sistema estable, pero podría mejorarse. Monitorea voltaje y corriente para evitar situaciones inesperadas." 
            if resultado  >= 80 and resultado <=100:
                recomendacion = "El sistema está en condiciones óptimas. Mantén un mantenimiento regular para garantizar su buen funcionamiento."
                 
            #Cargar el mensaje 
            #label_deficiente.config( text=f"{"-  "}{resporcdef}% deficiente ")
            label_deficiente.config(text=f"-  {resporcdef}% deficiente")
            label_aceptable.config( text=f"-  {resporcacep}% aceptable ")
            label_optimo.config( text=f"-  {resporcopt}%optimo ")
            label_recomendacion.config( text=f"{'Recomendacion: ' }{recomendacion}")
        else:
            messagebox.showwarning("Error", "Debes ingresar valores en ambos campos.")
            
    #variables
    voltaje = ctrl.Antecedent(np.arange(0, 17, 0.1), 'Voltaje')
    corriente = ctrl.Antecedent(np.arange(0, 71, 1), 'Corriente')
    estado = ctrl.Consequent(np.arange(0, 101, 1), 'Estado')
    
    #Membresia funcion voltaje
    voltaje['bajo'] = fuzz.trapmf(voltaje.universe, [0, 0, 9, 12])
    voltaje['medio'] = fuzz.trapmf(voltaje.universe, [9, 12, 13,14])
    voltaje['normal'] = fuzz.trapmf(voltaje.universe, [13, 14, 16, 17])

    #Membresia funcion servicio
    corriente['baja'] = fuzz.trapmf(corriente.universe, [0, 0, 20, 30])
    corriente['media'] = fuzz.trapmf(corriente.universe, [20,30, 40, 50])
    corriente['normal'] = fuzz.trapmf(corriente.universe, [40, 50, 70, 71])

    #Membresia funcion estado
    estado['deficiente'] = fuzz.trapmf(estado.universe, [0,0, 40, 50])
    estado['aceptable'] = fuzz.trapmf(estado.universe, [40,50,70, 80])
    estado['optimo'] = fuzz.trapmf(estado.universe, [70, 80, 100,101])
    
    #Reglas
    Regla1 = ctrl.Rule(voltaje['bajo'], estado['deficiente'])
    Regla2 = ctrl.Rule(voltaje['medio'] & corriente['baja'], estado['deficiente'])
    Regla3 = ctrl.Rule(voltaje['medio'] & corriente['media'], estado['aceptable'])
    Regla4 = ctrl.Rule(voltaje['medio'] & corriente['normal'], estado['aceptable'])
    Regla5 = ctrl.Rule(voltaje['normal'] & corriente['baja'], estado['deficiente'])
    Regla6 = ctrl.Rule(voltaje['normal'] & corriente['media'], estado['aceptable'])
    Regla7 = ctrl.Rule(voltaje['normal'] & corriente['normal'], estado['optimo'])
    
    #Cargando reglas
    sistemacarga = ctrl.ControlSystem([Regla1,Regla2,Regla3,Regla4,Regla5,Regla6,Regla7])
    carga = ctrl.ControlSystemSimulation(sistemacarga)
    
    # Validación de entrada
    validacion1 = root.register(validar_entrada1)
    validacion2 = root.register(validar_entrada2)
    
   

    #Titulo
    tk.Label(root, text="Area de Sistema de carga", font=("Arial Black", 15)).pack(pady=40 )    
        
    #Formulario    
    tk.Label(root, text="llene los campos:", font=("Arial", 12)).pack(pady=10)
    tk.Label(root, text="Ingrese el voltaje de la bateria (0-16):").pack()
    entrada1 = tk.Entry(root, validate="key", validatecommand=(validacion1, "%P"))
    entrada1.pack()
    tk.Label(root, text="Ingrese la corriente del alternador (0-70):").pack()
    entrada2 = tk.Entry(root, validate="key", validatecommand=(validacion2, "%P"))
    entrada2.pack()
    tk.Button(root, text="Enviar", command=enviar).pack(pady=10)
    
    #Mostrar mensajes
    frame = tk.Frame(root,  width=250, height=100)
    frame.pack( side="top", anchor="nw", padx=10, pady=10)
    frame.pack_propagate(False)
    
    #Boton para regresar
    tk.Button(root, text="Volver", command=volver, font=("Arial", 12), bg="blue", fg="white").pack(side="left")
   
   
    #Mensajes
    label_deficiente = tk.Label(frame, text="", font=("Arial", 12), fg="red")
    label_deficiente.pack()
    label_aceptable = tk.Label(frame, text="", font=("Arial", 12), fg="orange")
    label_aceptable.pack()
    label_optimo = tk.Label(frame, text="", font=("Arial", 12), fg="green")
    label_optimo.pack()
    label_recomendacion = tk.Label(root, text="", font=("Arial", 12), fg="#873600")
    label_recomendacion.pack()
    
    

    root.mainloop()
    