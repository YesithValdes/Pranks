import tkinter as tk
import random

def abrir_ventana():
    ventana = tk.Tk()
    ventana.title("¡Broma!")
    ventana.geometry(f"200x100+{random.randint(0, 500)}+{random.randint(0, 500)}")
    label = tk.Label(ventana, text="😜 ¡Te pillé!")
    label.pack()
    ventana.after(1000, abrir_ventana)  # Abre otra ventana al segundo
    ventana.mainloop()

abrir_ventana()
