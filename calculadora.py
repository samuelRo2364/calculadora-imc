import tkinter as tk
from tkinter import messagebox
import os
import json
from datetime import datetime

# Ruta para almacenar historiales
DATA_DIR = "historial_usuarios"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Función para calcular el IMC
def calcular_imc():
    try:
        peso = float(entry_peso.get())
        altura = float(entry_altura.get())
        edad = int(entry_edad.get())
        genero = var_genero.get()
        usuario = entry_usuario.get().strip()

        if not usuario:
            messagebox.showerror("Error", "Debe ingresar un nombre de usuario.")
            return

        imc = peso / (altura ** 2)
        imc = round(imc, 2)

        resultado = f"IMC: {imc} - {interpretar_imc(imc)}"

        # Sugerencias
        dieta = sugerencia_dieta(imc)
        rutina = sugerencia_rutina(edad, genero)

        # Mostrar resultados
        resultado_text.set(resultado)
        dieta_text.set(dieta)
        rutina_text.set(rutina)

        # Guardar historial
        guardar_historial(usuario, imc)

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores válidos (números en peso, altura y edad).")

# Interpretación del IMC
def interpretar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 24.9:
        return "Normal"
    elif 25 <= imc < 29.9:
        return "Sobrepeso"
    else:
        return "Obesidad"

# Dieta sugerida
def sugerencia_dieta(imc):
    if imc < 18.5:
        return "Dieta rica en calorías, proteínas y carbohidratos saludables."
    elif 18.5 <= imc < 24.9:
        return "Mantenga una dieta balanceada con frutas, vegetales, proteínas magras."
    elif 25 <= imc < 29.9:
        return "Reduzca azúcares y grasas, aumente verduras y proteínas magras."
    else:
        return "Dieta baja en calorías, evite azúcares y harinas refinadas."

# Rutina sugerida (sin condiciones físicas)
def sugerencia_rutina(edad, genero):
    if edad < 18:
        return "Actividades físicas recreativas, deportes y juegos al aire libre."
    elif 18 <= edad < 60:
        if genero == "Masculino":
            return "Rutina con pesas moderadas + cardio (30 min)."
        else:
            return "Cardio + tonificación muscular 5 días a la semana."
    else:
        return "Ejercicio suave: caminatas, yoga, estiramientos suaves."

# Guardar historial en archivo JSON
def guardar_historial(usuario, imc):
    archivo = os.path.join(DATA_DIR, f"{usuario}.json")
    historial = []

    if os.path.exists(archivo):
        with open(archivo, "r") as f:
            historial = json.load(f)

    historial.append({
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "imc": imc
    })

    with open(archivo, "w") as f:
        json.dump(historial, f, indent=4)

# Ver historial
def ver_historial():
    usuario = entry_usuario.get().strip()
    if not usuario:
        messagebox.showerror("Error", "Ingrese un usuario para ver el historial.")
        return

    archivo = os.path.join(DATA_DIR, f"{usuario}.json")
    if not os.path.exists(archivo):
        messagebox.showinfo("Historial", "No hay historial para este usuario.")
        return

    with open(archivo, "r") as f:
        historial = json.load(f)

    historial_str = "\n".join([f"{item['fecha']}: IMC = {item['imc']}" for item in historial])
    messagebox.showinfo(f"Historial de {usuario}", historial_str)

# Interfaz gráfica
ventana = tk.Tk()
ventana.title("Calculadora de IMC")
ventana.geometry("500x600")

tk.Label(ventana, text="Usuario:").pack()
entry_usuario = tk.Entry(ventana)
entry_usuario.pack()

tk.Label(ventana, text="Peso (kg):").pack()
entry_peso = tk.Entry(ventana)
entry_peso.pack()

tk.Label(ventana, text="Altura (m):").pack()
entry_altura = tk.Entry(ventana)
entry_altura.pack()

tk.Label(ventana, text="Edad:").pack()
entry_edad = tk.Entry(ventana)
entry_edad.pack()

tk.Label(ventana, text="Género:").pack()
var_genero = tk.StringVar()
var_genero.set("Masculino")
tk.OptionMenu(ventana, var_genero, "Masculino", "Femenino", "Otro").pack()

tk.Button(ventana, text="Calcular IMC", command=calcular_imc).pack(pady=10)
tk.Button(ventana, text="Ver historial", command=ver_historial).pack()

resultado_text = tk.StringVar()
tk.Label(ventana, textvariable=resultado_text, fg="blue", font=("Arial", 12)).pack(pady=10)

dieta_text = tk.StringVar()
tk.Label(ventana, text="Sugerencia de dieta:", font=("Arial", 10, "bold")).pack()
tk.Label(ventana, textvariable=dieta_text, wraplength=400).pack()

rutina_text = tk.StringVar()
tk.Label(ventana, text="Rutina recomendada:", font=("Arial", 10, "bold")).pack()
tk.Label(ventana, textvariable=rutina_text, wraplength=400).pack()

ventana.mainloop()
