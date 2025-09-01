import cv2
import numpy as np

import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk, filedialog, messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from modules import gui, ColorModels, Filtros
# ---------------- GLOBALS ----------------

IMAGEN_og = None
IMAGEN_current = None
IMAGEN_display = None
isRGB = True

def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()

def load_image():
    global IMAGEN_current, IMAGEN_og, scrollable_frame
    
    file_path = filedialog.askopenfilename(
        title="Seleccionar Imagen",
        filetypes=[
            ("Archivos de imagen", "*.jpg *.jpeg *.png *.bmp *.tiff *.gif"),
            ("JPEG", "*.jpg *.jpeg"),
            ("PNG", "*.png"),
            ("Todos los archivos", "*.*")
        ]
    )
    
    if file_path:
        print(file_path)
        try:
            # Cargar imagen con OpenCV
            IMAGEN_og = cv2.imread(file_path)
            IMAGEN_current = IMAGEN_og.copy()
            
            # Actualizar display
            canvasON()
            clear_frame(scrollable_frame)
            show_image()
            showHistogrma(('b','g','r'),('B','G','R'))

        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la imagen: {str(e)}")
            IMAGEN_og = None
            IMAGEN_current = None

def reset_image():
    global IMAGEN_current, IMAGEN_og

    if IMAGEN_og is None:
        messagebox.showerror("Alerta", "No se ha cargado ninguna imágen")
    else:
        IMAGEN_current = IMAGEN_og.copy()
        show_image()
        showHistogrma(('b','g','r'),('B','G','R'))

def show_image():
    global IMAGEN_current, IMAGEN_display
    
    """Actualiza la visualización de la imagen en el canvas"""
    if IMAGEN_current is not None:
        # Convertir de BGR a RGB para PIL
        image_rgb = cv2.cvtColor(IMAGEN_current, cv2.COLOR_BGR2RGB)
        
        # Convertir a PIL Image
        pil_image = Image.fromarray(image_rgb)
        
        # Redimensionar si es muy grande (máximo 600px)
        width, height = pil_image.size
        max_size = 500
        if width > max_size or height > max_size:
            ratio = min(max_size/width, max_size/height)
            new_width = int(width * ratio)
            new_height = int(height * ratio)
            pil_image = pil_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convertir a PhotoImage
        IMAGEN_display = ImageTk.PhotoImage(pil_image)
        
        # Limpiar canvas y mostrar imagen
        canvas.delete("all")
        canvas.create_image(10, 10, anchor=tk.NW, image=IMAGEN_display)


def convertColor(type:str):
    global IMAGEN_current
    IMG = ColorModels.Imagen(IMAGEN_current)
    IMG.convertir_a(type)
    return IMG.img

# ---------------- Ventana principal ----------------

root = tk.Tk()
root.title("Proyecto C1")
root.geometry("900x600")

# Configuración del grid principal
root.rowconfigure(1, weight=1)  # la fila central ocupa el resto
root.columnconfigure(0, weight=1)  # aside izq
root.columnconfigure(1, weight=5)  # columna central más grande
root.columnconfigure(2, weight=1)  # aside der

# ---------------- Aside Izquierdo con Scroll ----------------

aside_left_frame = tk.Frame(root, bg="#f0f0f0")
aside_left_frame.grid(row=1, column=0, sticky="nsew")

aside_left_canvas = tk.Canvas(aside_left_frame, bg="#f0f0f0", width=150)
scrollbar = ttk.Scrollbar(aside_left_frame, orient="vertical", command=aside_left_canvas.yview)
scrollable_frame = tk.Frame(aside_left_canvas, bg="#f0f0f0")

scrollable_frame.bind(
    "<Configure>",
    lambda e: aside_left_canvas.configure(scrollregion=aside_left_canvas.bbox("all"))
)

aside_left_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
aside_left_canvas.configure(yscrollcommand=scrollbar.set)

aside_left_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


def loadColors():
    global scrollable_frame, IMAGEN_current
    
    if IMAGEN_og is None:
        messagebox.showerror("Alerta", "No se ha cargado ninguna imágen")
    else:
        clear_frame(scrollable_frame)
        GUI_COLORES = gui.ColoresGUI(scrollable_frame, IMAGEN_current)
        GUI_COLORES.draw()

        def aux():
            global IMAGEN_current
            IMAGEN_current = GUI_COLORES.img
            show_image()
            showHistogrma(GUI_COLORES.meta[0],GUI_COLORES.meta[1])

        btn_acept = tk.Button(scrollable_frame, text="Aplicar", background="#b3ebae", command= aux)
        btn_acept.grid(column=0, row=5, padx=5, pady=5)

def loadFiltros():
    global scrollable_frame, IMAGEN_current

    if IMAGEN_og is None:
        messagebox.showerror("Alerta", "No se ha cargado ninguna imágen")
    else:
        GUI_FILTRO = gui.FiltrosGUI(scrollable_frame)
        GUI_FILTRO.draw()


        def aux():
            global IMAGEN_current

            if GUI_FILTRO.meta == None :
                messagebox.showerror("Alerta", "Primero debe cargar los filtros")

            data = GUI_FILTRO.meta

            IMAGEN_current = Filtros.apply_filter(
                IMAGEN_current,
                kind=data["tipo"],
                sigma=data["sigma"],
                ksize=data["kernel"]
            )
            
            show_image()
            showHistogrma(('b','g','r'),('B','G','R'))

        btn_acept = tk.Button(scrollable_frame, text="Aplicar a Imagen", background="#b3ebae", command= aux)
        btn_acept.grid(column=0, row=11, padx=5, pady=5)

def loadRuido():
    global scrollable_frame, IMAGEN_current

    if IMAGEN_og is None:
        messagebox.showerror("Alerta", "No se ha cargado ninguna imágen")
    else:
        GUI_RUIDO = gui.RuidoGUI(scrollable_frame,IMAGEN_current)
        GUI_RUIDO.draw()

        def aux():
            global IMAGEN_current

            IMAGEN_current = GUI_RUIDO.img
            show_image()
            showHistogrma(('b','g','r'),('B','G','R'))

        btn_acept = tk.Button(scrollable_frame, text="Aplicar a Imagen", background="#b3ebae", command= aux)
        btn_acept.grid(column=0, row=11, padx=5, pady=5) 
    
def loadTransf():
    global scrollable_frame, IMAGEN_current

    if IMAGEN_og is None:
        messagebox.showerror("Alerta", "No se ha cargado ninguna imágen")
    else:
        GUI_TRANSF = gui.TransformGUI(scrollable_frame,IMAGEN_current)
        GUI_TRANSF.draw()

        def aux():
            global IMAGEN_current

            IMAGEN_current = GUI_TRANSF.img
            show_image()
            showHistogrma(('b','g','r'),('B','G','R'))

        btn_acept = tk.Button(scrollable_frame, text="Aplicar a Imagen", background="#b3ebae", command= aux)
        btn_acept.grid(column=0, row=11, padx=5, pady=5) 

aside_left_label = tk.Label(aside_left_frame, font=("Arial", 10))
aside_left_label.pack(padx=10, pady=5)

# ---------------- Espacio Central ----------------
center_frame = tk.Frame(root, bg="#cce5ff")
center_frame.grid(row=1, column=1, sticky="nsew")

label_center = tk.Label(center_frame, text="Carga una imágen para empezar", bg="#cce5ff", font=("Arial", 16))
label_center.pack(expand=True)

canvas = tk.Canvas(center_frame, bg="white", relief=tk.SUNKEN, bd=1)

v_scrollbar = tk.Scrollbar(canvas, orient=tk.VERTICAL, command=canvas.yview)
h_scrollbar = tk.Scrollbar(canvas, orient=tk.HORIZONTAL, command=canvas.xview)

canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)

def canvasON():
    label_center.destroy()
    
    canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)

# ---------------- Aside Derecho ----------------

aside_right = tk.Frame(root, bg="#f9f9f9")
aside_right.grid(row=1, column=2, sticky="nsew")

def showHistogrma(colors,names):
    global IMAGEN_current
    
    clear_frame(aside_right)
    imgSplit = cv2.split(IMAGEN_current.copy())

    for i, channel in enumerate(imgSplit):
        fig = Figure(figsize=(4,2), dpi=50)      
        hist = fig.add_subplot()
        hist.hist
        hist.hist(channel.ravel(), 256, [0, 256], color = colors[i], alpha = 0.6)
        hist.set_title(f"Histograma en {names[i]}")
        canva = FigureCanvasTkAgg(fig, master=aside_right)
        canva.draw()
        canva.get_tk_widget().pack()

    brillo_label = tk.Label(aside_right, text=f"Brillo: {np.round(np.mean(IMAGEN_current),2)}...", bg="#cce5ff", font=("Arial", 16))
    brillo_label.pack()

    contr_label = tk.Label(aside_right, text=f"Contraste: {np.round(np.mean((IMAGEN_current - np.mean(IMAGEN_current)) ** 2),2)}...", bg="#cce5ff", font=("Arial", 16))
    contr_label.pack()

#for i in range(4):
#    frame = tk.Frame(aside_right, bg="#e6e6e6", relief="ridge", borderwidth=2)
#    frame.grid(row=i, column=0, sticky="nsew", padx=5, pady=5)
#    tk.Label(frame, text=f"Sección {i+1}").pack(expand=True)

# ---------------- Barra Superior ----------------

def creditos():
    messagebox.showinfo("Créditos", "Hecho por: \r Juan Pablo Zorro \r Sergio Mendez \r Sofía Marín \r Sergio Palacios")

top_bar = tk.Frame(root, bg="#ddd", height=50)
top_bar.grid(row=0, column=0, columnspan=3, sticky="nsew")
top_bar.grid_propagate(False)

btn_CargarImg = tk.Button(top_bar, text="Cargar Imágen", background="#b3ebae", command=load_image)
btn_CargarImg.grid(row=0, column=0, padx=5, pady=5)

btn_ResetImg = tk.Button(top_bar, text="Restaurar", background="#aeebe2", command=reset_image)
btn_ResetImg.grid(row=0, column=1, padx=5, pady=5)

btn_Color = tk.Button(top_bar, text="Espacios de Color", command=loadColors)
btn_Color.grid(row=0, column=2, padx=5, pady=5)

btn_Filtro = tk.Button(top_bar, text="Filtros", command=loadFiltros)
btn_Filtro.grid(row=0, column=3, padx=5, pady=5)

btn_Ruido = tk.Button(top_bar, text="Ruido", command=loadRuido)
btn_Ruido.grid(row=0, column=4, padx=5, pady=5)

btn_Trans = tk.Button(top_bar, text="Transformaciones", command=loadTransf)
btn_Trans.grid(row=0, column=5, padx=5, pady=5)

btn_creditos = tk.Button(top_bar, text="Creditos", command=creditos)
btn_creditos.grid(row=0, column=6, padx=5, pady=5)

root.mainloop()