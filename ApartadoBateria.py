import clips
import tkinter as tk
from tkinter import ttk

def abrir_ventana_diagnostico_Bateria(ventana_principal):  
    root = tk.Toplevel()  
    root.title("Diagnóstico de Bateria")
    root.geometry("400x400")
    
    def volver():
        root.destroy()  
        ventana_principal.deiconify()

    # Variables de los checkboxes
    var_motor = tk.BooleanVar()
    var_bateria = tk.BooleanVar()

    # Crear entorno CLIPS
    env = clips.Environment()
    
    # Definir plantillas y reglas en CLIPS
    env.build("""
        (deftemplate estado 
        (slot motor-no-arranca) (slot bateria-cargada))
    """)
    env.build("""
        (defrule ReglaBateria1
            (estado (motor-no-arranca TRUE) (bateria-cargada FALSE)) 
            => 
            (assert (bateria-descargada))
        )
    """)
    env.build("""
        (defrule ReglaBateria2
            (estado (motor-no-arranca FALSE) (bateria-cargada TRUE)) 
            => (assert (alternador-defectuoso))
        )
    """)
    env.build("""
        (defrule ReglaBateria3
            (estado (motor-no-arranca TRUE) (bateria-cargada TRUE)) 
            => (assert (mal-contacto-en-los-bornes))
        )
    """)

    # Función para ejecutar CLIPS y mostrar diagnóstico
    def diagnosticar():
        
        env.reset()
        motor_no_arranca = var_motor.get()
        bateria_cargada = var_bateria.get()

        hecho = f"(estado (motor-no-arranca {'TRUE' if motor_no_arranca else 'FALSE'}) (bateria-cargada {'TRUE' if bateria_cargada else 'FALSE'}))"
        env.assert_string(hecho)

        env.run()
        

        Solucion =""
        Diagnostico = "No se encontraron problemas"
        
        for fact in env.facts():
            
            factString=str(fact)
            if"bateria-descargada" in factString:
                Solucion = "Revisar y cargar batería o remplazarla"
                Diagnostico = " Bateria Descargada"
        
            if"alternador-defectuoso" in factString:
                Solucion = "Revisar alternador y regulador de voltaje"
                Diagnostico = "Alternador defectuoso"
        
            if"mal-contacto-en-los-bornes" in factString:
                Solucion = "Limpiar y apretar los terminales de la batería"
                Diagnostico = " Mal contacto en los bornes"
                        
        # Cargar mensajes
        #label_Posible_Solucion.config( text=f"{"Posible solucion:" if Diagnostico!= "No se encontraron problemas" else ""} {Solucion}")
        label_Posible_Solucion.config( text=f"{'Posible solucion:' if Diagnostico != 'No se encontraron problemas' else ''} {Solucion}")
        #label_Diagnostico.config( text=f"{"Diagnostico:" if Diagnostico!= "No se encontraron problemas" else ""} {Diagnostico } ")
        label_Diagnostico.config( text=f"{'Diagnostico:' if Diagnostico != 'No se encontraron problemas' else ''} {Diagnostico}")

        

        
     #Etiquetas de pagina   
    tk.Label(root, text="Area de bateria", font=("Arial Black", 15)).pack(pady=40 )    
        
    # Crear los checkboxes
    tk.Label(root, text="Seleccione los síntomas:", font=("Arial", 12)).pack(pady=10)
    tk.Checkbutton(root, text="El motor no arranca", variable=var_motor,  font=("Arial", 10)).pack(fill="x", pady=10)
    tk.Checkbutton(root, text="La batería está cargada", variable=var_bateria, font=("Arial", 10)).pack(fill="x")
    
    
    # Botón para diagnosticar
    tk.Button(root, text="Diagnosticar", command=diagnosticar, font=("Arial", 12)).pack(pady=40)
    tk.Button(root, text="Volver", command=volver, font=("Arial", 12), bg="blue", fg="white").pack(side="left")
   
    
    #Mostrar mensajes
    label_Diagnostico = tk.Label(root, text="", font=("Arial", 12), fg="red")
    label_Diagnostico.pack(fill="x")
    
    label_Posible_Solucion = tk.Label(root, text="", font=("Arial", 12), fg="green")
    label_Posible_Solucion.pack(fill="x")
    
    root.mainloop()
    
  








    
    