import cv2
import matplotlib.pyplot as plt


conversiones = {
    # De RGB a otros
    ("RGB", "HSV"): cv2.COLOR_RGB2HSV,
    ("RGB", "LAB"): cv2.COLOR_RGB2Lab,
    ("RGB", "XYZ"): cv2.COLOR_RGB2XYZ,
    ("RGB", "YCR_CB"): cv2.COLOR_RGB2YCrCb,

    #  otros modelos a rgb
    ("HSV", "RGB"): cv2.COLOR_HSV2RGB,
    ("LAB", "RGB"): cv2.COLOR_Lab2RGB,
    ("XYZ", "RGB"): cv2.COLOR_XYZ2RGB,
    ("YCR_CB", "RGB"): cv2.COLOR_YCrCb2RGB,
}


# Clase padre
class ModeloColor:
    def __init__(self, nombre):
        self.nombre = nombre

    def convertir_a(self, img, destino):
        """
        Convertir a: 
        RGB, HSV, LAB, XYZ, YCR_CB
        """
        if destino == self.nombre:
            return img, self  # queda igual

        
        if self.nombre != "RGB" and destino != "RGB": # hice que simpre pase a rgb y de ahi conviertq al otro modelo
            
            intermedio, _ = self.convertir_a(img, "RGB")
            
            return ModeloColor("RGB").convertir_a(intermedio, destino)

        clave = (self.nombre, destino)
        if clave not in conversiones:
            raise ValueError(f"No existe conversión de {self.nombre} a {destino}")

        code = conversiones[clave]
        nueva_img = cv2.cvtColor(img, code)
        return nueva_img, clases_modelos[destino]()

    def mostrar_canales(self, img):
       
        canales = cv2.split(img)
        nombres = ["Canal 1", "Canal 2", "Canal 3"]

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{self.nombre} - {nombres[i]}")
            plt.axis("off")
        plt.show()


# Subclases de modelo color
class Rgb(ModeloColor):
    def __init__(self):
        super().__init__("RGB")

    def mostrar_canales(self, img):
        nombres = ["R", "G", "B"]
        canales = cv2.split(img)

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{nombres[i]}")
            plt.axis("off")
        plt.show()


class Hsv(ModeloColor):
    def __init__(self):
        super().__init__("HSV")

    def mostrar_canales(self, img):
        nombres = ["Hue", "Saturación", "Valor"]
        canales = cv2.split(img)

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{nombres[i]}")
            plt.axis("off")
        plt.show()


class Lab(ModeloColor):
    def __init__(self):
        super().__init__("LAB")

    def mostrar_canales(self, img):
        nombres = ["L*", "a*", "b*"]
        canales = cv2.split(img)

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{nombres[i]}")
            plt.axis("off")
        plt.show()


class Xyz(ModeloColor):
    def __init__(self):
        super().__init__("XYZ")

    def mostrar_canales(self, img):
        nombres = ["X", "Y", "Z"]
        canales = cv2.split(img)

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{nombres[i]}")
            plt.axis("off")
        plt.show()


class Ycrcb(ModeloColor):
    def __init__(self):
        super().__init__("YCR_CB")

    def mostrar_canales(self, img):
        nombres = ["Y", "Cr", "Cb"]
        canales = cv2.split(img)

        plt.figure(figsize=(12, 4))
        for i, canal in enumerate(canales):
            plt.subplot(1, 3, i+1)
            plt.imshow(canal, cmap="gray")
            plt.title(f"{nombres[i]}")
            plt.axis("off")
        plt.show()



# Diccionario de clases para cambiar atriguto al obj
clases_modelos = {  
    "RGB": Rgb,
    "HSV": Hsv,
    "LAB": Lab,
    "XYZ": Xyz,
    "YCR_CB": Ycrcb,
}


class Imagen:
    def __init__(self, img):
        if img is None:
            raise FileNotFoundError("No hay imagen en la ruta dada")

        self.img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.img_original = self.img.copy()
        self.modelo_color = Rgb()

    def mostrar(self):
        plt.imshow(self.img)
        plt.axis("off")
        plt.title(f"Modelo: {self.modelo_color.nombre}")
        plt.show()

    def convertir_a(self, destino):
        self.img, self.modelo_color = self.modelo_color.convertir_a(self.img, destino)
        print(f"Imagen convertida a {self.modelo_color.nombre}")

    def mostrar_canales(self):
        self.modelo_color.mostrar_canales(self.img)


# -------------------------
# VEMOS QUE tODO FuNCINONe 
# -------------------------

""""
imagen1 = Imagen("objetos/CNBV3929.JPG")
imagen1.mostrar()
imagen1.convertir_a("HSV")
imagen1.mostrar()
imagen1.mostrar_canales()
imagen1.convertir_a("LAB")
imagen1.mostrar()
imagen1.mostrar_canales()
imagen1.convertir_a("XYZ")
imagen1.mostrar()
imagen1.mostrar_canales()
imagen1.convertir_a("YCR_CB")
imagen1.mostrar()
imagen1.mostrar_canales()
imagen1.convertir_a("RGB")
imagen1.mostrar()
imagen1.mostrar_canales()

"""