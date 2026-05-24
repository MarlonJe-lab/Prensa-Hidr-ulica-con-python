import tkinter as tk
from tkinter import messagebox
import math

def calc_y_animat():
    try:
        masa_b = float(entry_masa_b.get())
        radio_a = float(entry_radio_a.get())
        radio_b = float(entry_radio_b.get())

        if radio_a <= 0 or radio_b <= 0:
            messagebox.showerror("ERROR","Lo sentimos pero solo se admiten valores mayores a cero")
            return
        
        area_a = math.pi * (radio_a ** 2)
        area_b = math.pi * (radio_b ** 2)
        
        fuerza_b = masa_b * 9.81
        fuerza_a = fuerza_b * (area_a/area_b)

        label_resultado.config(text=f"Fuerza necesaria en A: {fuerza_a:.2f}N")

        canvas.delete("dinámico")

        #DIBUJAR FLUIDO ADAPTADO A LOS NUEVOS ANCHOS
        #FLUIDO BASE INFERIOR QUE UNE AMBOS LADOS
        canvas.create_rectangle(50, 200, 350, 240, fill="#2196F3", outline="", tags="dinámico")
        #fluido en a
        canvas.create_rectangle(50, 140,50 + (radio_a * 10), 220, fill="#2196F3", outline="", tags="dinámico")
        #fluido en b
        canvas.create_rectangle(350 - (radio_b * 10), 100, 350, 220, fill="#2196F3", outline="", tags="dinámico")

        #dibujar piston a
        piston_a_izq = 50
        piston_a_der = 50 + (radio_a * 10)
        canvas.create_rectangle(piston_a_izq, 140, piston_a_der, 155, fill="#757575", outline="black", tags="dinámico")
        canvas.create_line((piston_a_izq + piston_a_der)/2, 80, (piston_a_izq + piston_a_der)/2, 140, width=4, fill="#424242",tags="dinámico")
        
        #dibujar piston b confiamos en el progreso
        piston_b_izq = 350 - (radio_b * 10)
        piston_b_der = 350
        canvas.create_rectangle(piston_b_izq,100, piston_b_der, 155, fill="#757575", outline="black", tags="dinámico")
        canvas.create_line((piston_b_izq + piston_b_der)/2, 40, (piston_b_izq + piston_b_der)/2, 100, width=4, fill="#424242", tags="dinámico")
        
        #dibujar la supuesta carga sobre pist b
        centro_b  = (piston_b_izq + piston_b_der)/2
        canvas.create_rectangle(centro_b - 20, 70, centro_b + 20, 100, fill="#FF5722", tags="dinámico")
        canvas.create_text(centro_b, 85, text="B", fill="white", font=("Times_New_Roman", 10, "bold"), tags="dinámico")

    except ValueError:
        messagebox.showerror("ERROR", "Por favor, introduce solo numeros válidos")                           

#--- configurar ventana principal---
ventana = tk.Tk()
ventana.title("Prensa Hidráulica interactiva")
ventana.geometry("450x450")
ventana.configure(bg="#F5F5F5")

#AHORA LOS INPUTS
frame_inputs = tk.Frame(ventana, bg="#F5F5F5")
frame_inputs.pack(pady=15)

#MASA B
tk.Label(frame_inputs, text="Masa de B(kg)", font=("Times_New_Roman", 10), bg="#F5F5F5").grid(row=0, column=0, padx=5, pady= 5, sticky="e")
entry_masa_b = tk.Entry(frame_inputs,width=10, font=("Times_New_Roman", 10))
entry_masa_b.insert(0,"50")#Valor inciial por defecto
entry_masa_b.grid(row=0,column=1,padx=5,pady=5)

#radio A
tk.Label(frame_inputs, text="Radio Pistón A(cm)", font=("Times_New_Roman",10), bg="#F5F5F5").grid(row=1, column=0, padx= 5, pady=5, sticky="e")
entry_radio_a = tk.Entry(frame_inputs, width=10, font=("Times_New_Roman", 10))
entry_radio_a.insert(0, "3")
entry_radio_a.grid(row=1,column=1, padx=5, pady=5)

#radio b
tk.Label(frame_inputs,text="Radio Pistón B(cm)", font=("Times_New_Roman", 10), bg="#F5F5F5").grid(row=2, column=0, padx=5,pady=5, sticky="e")
entry_radio_b = tk.Entry(frame_inputs, width=10, font=("Times_New_Roman", 10))
entry_radio_b.insert(0, "9")
entry_radio_b.grid(row=2, column=1, padx=5, pady=5)

#BOTON DE ACTION
boton_calcular = tk.Button(ventana, text="Calcular y Simular", command=calc_y_animat, bg="#2196F3", fg="white", font=("Times_New_Roman", 11, "bold"), padx=10, pady=5)
boton_calcular.pack(pady=10)

#Panel de resultados :D
label_resultado = tk.Label(ventana, text="Fuerza necesaria en A:  N", font=("Times_New_Roman", 11, "bold"), bg="#F5F5F5", fg="#4CAF50")
label_resultado.pack(pady=10)

#Area Grafica
canvas = tk.Canvas(ventana, width=400, height=200, bg="white", highlightthickness=1, highlightbackground="#E0E0E0")
canvas.pack(pady=10)

#etiquetas fijas 
canvas.create_text(80, 250, text="LADO A(fuerza entrada)", font=("Times_New_Roman", 9, "italic"))
canvas.create_text(320, 250, text="Lado B(carga elevada)", font=("Times_New_Roman",9,"italic"))

#Ejecutar
calc_y_animat()

ventana.mainloop()