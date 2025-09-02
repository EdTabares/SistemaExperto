import clips
import tkinter as tk
from tkinter import ttk

def abrir_ventana_diagnostico_Encendido(ventana_principal): 
    
    root = tk.Toplevel()  
    root.title(" Diagnóstico de Encendido")
    root.geometry("700x700")
    
    
    def volver():
        
        root.destroy() 
        ventana_principal.deiconify()

    # Variables de los checkboxes
    var_no_enciende = tk.BooleanVar()
    var_enciende_apaga = tk.BooleanVar()
    var_tarda_arrancar = tk.BooleanVar()

    # Crear entorno CLIPS
    env = clips.Environment()
    
    # Definir plantillas y reglas en CLIPS
    env.build("""
        (deftemplate estado 
        (slot motor-gira-pero-no-enciende)
        (slot motor-enciende-y-se-apaga)
        (slot tarda-mucho-en-arrancar))
    """)
    env.build("""
        (defrule ReglaEncendido1
            (estado (motor-gira-pero-no-enciende TRUE) (motor-enciende-y-se-apaga FALSE)(tarda-mucho-en-arrancar FALSE)) 
            => 
            (assert (fallo-en-la-bobina-de-encendido-o-modulo-de-encendido-dañado))
        )
    """)
    env.build("""
        (defrule ReglaEncendido2
            (estado (motor-gira-pero-no-enciende FALSE) (motor-enciende-y-se-apaga TRUE)(tarda-mucho-en-arrancar FALSE)) 
            => 
            (assert (problema-en-el-sensor-de-posición-del-cigüeñal))
        )
    """)
    env.build("""
        (defrule ReglaEncendido3
            (estado (motor-gira-pero-no-enciende FALSE) (motor-enciende-y-se-apaga FALSE)(tarda-mucho-en-arrancar TRUE)) 
            => 
            (assert (problema-en-los-cables-de-bujia))
        )
    """)


    # Función para ejecutar CLIPS y mostrar diagnóstico
    def diagnosticar():
        
        env.reset()
        motor_gira_pero_no_enciende = var_no_enciende.get() 
        motor_enciende_y_se_apaga = var_enciende_apaga.get()
        tarda_mucho_en_arrancar = var_tarda_arrancar.get()
        
        hecho = f"(estado (motor-gira-pero-no-enciende {'TRUE' if motor_gira_pero_no_enciende else 'FALSE'}) (motor-enciende-y-se-apaga {'TRUE' if motor_enciende_y_se_apaga else 'FALSE'}) (tarda-mucho-en-arrancar {'TRUE' if tarda_mucho_en_arrancar else 'FALSE'}))"
        env.assert_string(hecho)

        env.run()
        

        Solucion =""
        Diagnostico = "No se encontraron problemas"
        
        for fact in env.facts():
            
            factString=str(fact)
            if"fallo-en-la-bobina-de-encendido-o-modulo-de-encendido-dañado" in factString:
                Solucion = "Revisar bobina y módulo de encendido"
                Diagnostico = "fallo en la bobina de encendido o modulo de encendido dañado "
        
            if"problema-en-el-sensor-de-posición-del-cigüeñal" in factString:
                Solucion = "Verificar y remplazar sensor"
                Diagnostico = "problema en el sensor de posición del cigüeñal"
        
            if"problema-en-los-cables-de-bujia" in factString:
                Solucion = "Limpiar o remplazar bujías"
                Diagnostico = "problema  en los cables de bujia "        
        
        # Cargar mensajes
        #label_Posible_Solucion.config( text=f"{"Posible solucion:" if Diagnostico!= "No se encontraron problemas" else ""} {Solucion}")
        label_Posible_Solucion.config( text=f"{'Posible solucion:' if Diagnostico!= 'No se encontraron problemas' else ''} {Solucion}")
        #label_Diagnostico.config( text=f"{"Diagnostico:" if Diagnostico!= "No se encontraron problemas" else ""} {Diagnostico } ")
        label_Diagnostico.config( text=f"{'Diagnostico:' if Diagnostico!= 'No se encontraron problemas' else ''} {Diagnostico } ")
        
        
    # Etiqueta de area   
    tk.Label(root, text="Area de Encendido", font=("Arial Black", 15)).pack(pady=40 )     
        
    # Crear los checkboxes
    tk.Label(root, text="Seleccione el síntoma:", font=("Arial", 12)).pack(pady=10)
    tk.Checkbutton(root, text="El motor gira pero no enciende", variable=var_no_enciende,  font=("Arial", 10)).pack(fill="x", pady=10)
    tk.Checkbutton(root, text="El motor enciende y se apaga", variable=var_enciende_apaga,  font=("Arial", 10)).pack(fill="x")
    tk.Checkbutton(root, text="Tarda mucho en arrancar", variable=var_tarda_arrancar,  font=("Arial", 10)).pack(fill="x")

    # Botón para diagnosticar
    tk.Button(root, text="Diagnosticar", command=diagnosticar, font=("Arial", 12)).pack(pady=40)
    tk.Button(root, text="Volver", command=volver, font=("Arial", 12), bg="blue", fg="white").pack(side="left")

    # Mostrar mensajes
    label_Diagnostico = tk.Label(root, text="", font=("Arial", 12), fg="red")
    label_Diagnostico.pack(fill="x")
    
    label_Posible_Solucion = tk.Label(root, text="", font=("Arial", 12), fg="green")
    label_Posible_Solucion.pack(fill="x")
    
    root.mainloop()