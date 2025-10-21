import tkinter as tk
from tkinter import ttk

def abrir_ventana2(ventana1):
    ventana1.withdraw()
    ventana2 = tk.Toplevel()
    ventana2.title("ventana2")
    ventana2.geometry("400x300")
    
    btn_regresar_ventana1 = ttk.Button (ventana2, text="regresar a ventana 1", command=lambda: regresar_ventana1(ventana1, ventana2))
    btn_regresar_ventana1.pack(pady=10)
    
def regresar_ventana1(ventana1, ventana2):
    ventana2.destroy() #cierra ventana 1 
    ventana1.deiconify() #abre ventana2
    
def main():
    ventana1 = tk.Tk()
    ventana1.title("ventana1")
    ventana1.geometry("400x300")
    
    btn_abrir_ventana2 = ttk.Button(ventana1, text="abrir ventana 2", command=lambda: abrir_ventana2(ventana1))
    btn_abrir_ventana2.pack(pady=10)
    ventana1.mainloop()
if __name__ == "__main__":
    main()
    