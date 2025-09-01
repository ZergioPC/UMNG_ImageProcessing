import tkinter as tk
from modules import ColorModels, Ruido, Transforms

class ColoresGUI:
    def __init__(self, frame:tk.Frame, img):
        self.root = frame
        self.img = img
        self.meta = []
    
    def convertColor(self, type:str):
        IMG = ColorModels.Imagen(self.img)
        IMG.convertir_a(type)
        self.img = IMG.img

        match type:
            case "RGB":
                self.meta = [('r','g','b'),('R','G','B')]
            case "HSV":
                self.meta = [('k','gray','dimgray'),('Hue','Value','Saturation')]
            case "LAB":
                self.meta = [('gray','k','sienna'),('Lightness A','Channel B','Color Space')]
            case "XYZ":
                self.meta = [('r','g','b'),('X','Y','Z')]
            case "YCR_CB":
                self.meta = [('gray','r','b'),('Luminance','Red Chrom','Blue Color')]

    def draw(self):
        btn_rgb = tk.Button(self.root, text="RGB", command= lambda : self.convertColor("RGB"))
        btn_rgb.grid(column=0, row=0, padx=5, pady=5)

        btn_hsv = tk.Button(self.root, text="HSV", command= lambda : self.convertColor("HSV"))
        btn_hsv.grid(column=0, row=1, padx=5, pady=5)

        btn_lab = tk.Button(self.root, text="LAB", command= lambda : self.convertColor("LAB"))
        btn_lab.grid(column=0, row=2, padx=5, pady=5)

        btn_xyz = tk.Button(self.root, text="XYZ", command= lambda : self.convertColor("XYZ"))
        btn_xyz.grid(column=0, row=3, padx=5, pady=5)

        btn_ycr = tk.Button(self.root, text="YCR_CB", command= lambda : self.convertColor("YCR_CB"))
        btn_ycr.grid(column=0, row=4, padx=5, pady=5)


class FiltrosGUI:
    def __init__(self, frame:tk.Frame):
        self.root = frame
        self.meta = None

    def draw(self):

        frame_kernel = tk.LabelFrame(self.root, text="Kernel", padx=10, pady=10)
        frame_kernel.grid(column=0, row=0, padx=5, pady=5)

        # Botones de selección para Kernel (3, 5, 7)
        kernel_var = tk.IntVar(value=3)  # valor por defecto
        kernel_values = [3, 5, 7]
        for k in range(len(kernel_values)):
            tk.Radiobutton(frame_kernel, text=str(kernel_values[k]), variable=kernel_var, value=kernel_values[k]).grid(column=k, row=1, padx=5, pady=5)

        # ---------------- Sección Sigma ----------------
        frame_sigma = tk.LabelFrame(self.root, text="Sigma", padx=10, pady=10)
        frame_sigma.grid(column=0, row=2, padx=5, pady=5)

        sigma_var = tk.DoubleVar(value=0.5)
        sigma_slider = tk.Scale(frame_sigma, from_=0.0, to=1.0, resolution=0.01,
                                orient="horizontal", variable=sigma_var, length=250)
        sigma_slider.grid(column=0, row=3, padx=5, pady=5)

        # ---------------- Sección Tipo ----------------
        frame_tipo = tk.LabelFrame(self.root, text="Tipo", padx=10, pady=10)
        frame_tipo.grid(column=0, row=4, padx=5, pady=5)

        tipo_var = tk.StringVar(value="promedio")  # valor inicial

        tipos = ["Promedio", "Gaussiano", "Mediana", "Bilateral"]
        for t in range(len(tipos)):
            tk.Radiobutton(frame_tipo, text=tipos[t].capitalize(), variable=tipo_var, value=tipos[t]).grid(column=0, row=5+t, padx=5, pady=5)

        # ---------------- Botón para mostrar selección ----------------
        def aplicar():
            self.meta = {
                "kernel": kernel_var.get(),
                "sigma": sigma_var.get(),
                "tipo": tipo_var.get()
            }
            print(self.meta)

        btn = tk.Button(self.root, text="Cargar Ajustes", command=aplicar)
        btn.grid(column=0, row=10, padx=5, pady=5)


class RuidoGUI:
    def __init__(self, frame:tk.Frame, img):
        self.root = frame
        self.img = img
    
    def applyRuido(self, tipo):
        match tipo:
            case 0:
                self.img = Ruido.add_gaussian_noise(self.img)
            case 1:
                self.img = Ruido.add_salt_pepper_noise(self.img)
            case 2:
                self.img = Ruido.add_luminance_noise(self.img)

    def draw(self):
        btn_gauss = tk.Button(self.root, text="Gaussiano", command= lambda : self.applyRuido(0))
        btn_gauss.grid(column=0, row=0, padx=5, pady=5)

        btn_saltPep = tk.Button(self.root, text="Sal y Pimienta", command= lambda : self.applyRuido(1))
        btn_saltPep.grid(column=0, row=1, padx=5, pady=5)

        btn_lum = tk.Button(self.root, text="Luminancia", command= lambda : self.applyRuido(2))
        btn_lum.grid(column=0, row=2, padx=5, pady=5)

class TransformGUI:
    def __init__(self, frame:tk.Frame, img):
        self.root = frame
        self.img = img
    
    def applyTransf(self, tipo):
        match tipo:
            case 0:
                self.img = Transforms.adjust_brightness_contrast(self.img)
            case 1:
                self.img = Transforms.gamma_correction(self.img)
            case 2:
                self.img = Transforms.contrast_stretch(self.img)
            case 3:
                self.img = Transforms.equalize_global(self.img)
            case 4:
                self.img = Transforms.equalize_clahe(self.img)

    def draw(self):
        btn_1 = tk.Button(self.root, text="Brillo/Contraste", command= lambda : self.applyTransf(0))
        btn_1.grid(column=0, row=0, padx=5, pady=5)

        btn_2 = tk.Button(self.root, text="Gamma Corrección", command= lambda : self.applyTransf(1))
        btn_2.grid(column=0, row=1, padx=5, pady=5)

        btn_3 = tk.Button(self.root, text="Contrast Stretch", command= lambda : self.applyTransf(2))
        btn_3.grid(column=0, row=2, padx=5, pady=5)

        btn_4 = tk.Button(self.root, text="Ecualización Global", command= lambda : self.applyTransf(3))
        btn_4.grid(column=0, row=3, padx=5, pady=5)

        btn_5 = tk.Button(self.root, text="Ecualización Clahe", command= lambda : self.applyTransf(4))
        btn_5.grid(column=0, row=4, padx=5, pady=5)