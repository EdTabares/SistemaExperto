import clips
import tkinter as tk
from tkinter import ttk

def abrir_ventana_diagnostico_Iluminacion(ventana_principal):  
    
    root = tk.Toplevel()  
    root.title(" Diagnóstico de Iluminacion")
    root.geometry("700x700")
    
    def volver():
        
        root.destroy()  
        ventana_principal.deiconify()

    # Variables de los checkboxes
    var_luces = tk.BooleanVar()
    var_intermitentes = tk.BooleanVar()

    # Crear entorno CLIPS
    env = clips.Environment()
    
    # Definir plantillas y reglas en CLIPS
    env.build("""
        (deftemplate estado 
        (slot Luces-delanteras-no-funciona)
        (slot Intermitentes-parpadean-de-forma-irregular))
    """)
    env.build("""
        (defrule ReglaIluminacion1
            (estado (Luces-delanteras-no-funciona TRUE) (Intermitentes-parpadean-de-forma-irregular FALSE)) 
            => 
            (assert (Interruptor-de-luces-defectuoso-o-cable-dañado))
        )
    """)
    env.build("""
        (defrule ReglaIluminacion2
            (estado (Luces-delanteras-no-funciona FALSE) (Intermitentes-parpadean-de-forma-irregular TRUE)) 
            => 
            (assert (Falso-contacto-en-el-conector))
        )
    """)
    env.build("""
        (defrule ReglaIluminacion3
            (estado (Luces-delanteras-no-funciona TRUE) (Intermitentes-parpadean-de-forma-irregular TRUE)) 
            => 
            (assert (Problema-de-conexión-a-tierra-de-los-faros-o-fusibles-en-mal-estado ))
        )
    """)

    # Función para ejecutar CLIPS y mostrar diagnóstico
    def diagnosticar():
        
        env.reset()
        Luces_delanteras_no_funciona = var_luces.get() 
        Intermitentes_parpadean_de_forma_irregular = var_intermitentes.get()

        hecho = f"(estado (Luces-delanteras-no-funciona {'TRUE' if Luces_delanteras_no_funciona else 'FALSE'}) (Intermitentes-parpadean-de-forma-irregular {'TRUE' if Intermitentes_parpadean_de_forma_irregular else 'FALSE'}))"
        env.assert_string(hecho)

        env.run()
        

        Solucion =""
        Diagnostico = "No se encontraron problemas"
        
        for fact in env.facts():
            
            factString=str(fact)
            if"Interruptor-de-luces-defectuoso-o-cable-dañado" in factString:
                Solucion = "revisar el interruptor y la continuidad del cableado"
                Diagnostico = " Interruptor de luces defectuoso o cable dañado"
        
            if"Falso-contacto-en-el-conector" in factString:
                Solucion = "Revisar el conector"
                Diagnostico = "Falso contacto en el conector"
        
            if"Problema-de-conexión-a-tierra-de-los-faros-o-fusibles-en-mal-estado" in factString:
                Solucion = "Revisar y cambiar fusible y limpiar conexiones a tierra"
                Diagnostico = "Problema de conexión a tierra de los faros o fusibles en mal estado"        
        
        
        # Cargar mensajes
        #label_Posible_Solucion.config( text=f"{"Posible solucion:" if Diagnostico!= "No se encontraron problemas" else ""} {Solucion}")
        label_Posible_Solucion.config( text=f"{'Posible solucion:' if Diagnostico != 'No se encontraron problemas' else ''} {Solucion}")
        #label_Diagnostico.config( text=f"{"Diagnostico:" if Diagnostico!= "No se encontraron problemas" else ""} {Diagnostico } ")
        label_Diagnostico.config(text=f"{'Diagnostico:' if Diagnostico != 'No se encontraron problemas' else ''} {Diagnostico}")

    
    # Mensjae de area    
    tk.Label(root, text="Area de Iluminacion", font=("Arial Black", 15)).pack(pady=40 )     
        
    # Crear los checkboxes
    tk.Label(root, text="Seleccione los síntomas:", font=("Arial", 12)).pack(pady=10)
    tk.Checkbutton(root, text="Luces delanteras no funcionan", variable=var_luces, font=("Arial", 10)).pack(fill="x", pady=10)
    tk.Checkbutton(root, text="Intermitentes parpoadean de forma irregular", variable=var_intermitentes, font=("Arial", 10)).pack(fill="x")

    # Botón para diagnosticar
    tk.Button(root, text="Diagnosticar", command=diagnosticar, font=("Arial", 12)).pack(pady=40)
    tk.Button(root, text="Volver", command=volver, font=("Arial", 12), bg="blue", fg="white").pack(side="left")


    #Mostrar mensajes
    label_Diagnostico = tk.Label(root, text="", font=("Arial", 12), fg="red")
    label_Diagnostico.pack(fill="x")
    
    label_Posible_Solucion = tk.Label(root, text="", font=("Arial", 12), fg="green")
    label_Posible_Solucion.pack(fill="x")
    

    root.mainloop()