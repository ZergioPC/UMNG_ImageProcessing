import numpy as np
import cv2

def imread_from_bytes(b):
    arr = np.frombuffer(b, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)  # BGR
    return img

def ensure_uint8(img):
    img = np.clip(img, 0, 255)
    return img.astype(np.uint8)

def to_rgb(img_bgr):
    return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

def show_image(ax, img, title=""):
    ax.axis('off')
    if img.ndim == 2:
        ax.imshow(img, cmap='gray')
    else:
        # Asegurar RGB para mostrar
        if img.shape[2] == 3:
            # Si asumimos que viene en BGR, convertir a RGB para mostrar
            ax.imshow(to_rgb(img))
        else:
            ax.imshow(img)
    ax.set_title(title)

def compute_hist(img):
    # Retorna hist por canal (si RGB/BGR) o único si gris
    if img.ndim == 2:
        hist, bins = np.histogram(img.flatten(), 256, [0,256])
        return [(hist, bins)]
    else:
        hists = []
        for ch in range(3):
            hist, bins = np.histogram(img[:,:,ch].flatten(), 256, [0,256])
            hists.append((hist, bins))
        return hists
    
def convert_color(img_bgr, space):
    if space == 'BGR':
        return img_bgr
    if space == 'RGB':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
    if space == 'GRAY':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
    if space == 'HSV':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    if space == 'LAB':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    if space == 'YCrCb':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2YCrCb)
    if space == 'XYZ':
        return cv2.cvtColor(img_bgr, cv2.COLOR_BGR2XYZ)
    raise ValueError('Espacio de color no soportado')