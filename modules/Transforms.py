import cv2
import numpy as np
from modules.Utils import *
from skimage import exposure


def adjust_brightness_contrast(img, alpha=1.0, beta=0):
    # alpha: ganancia (contraste), beta: bias (brillo)
    out = cv2.convertScaleAbs(img, alpha=alpha, beta=beta)
    return out

def gamma_correction(img, gamma=1.0):
    inv = 1.0 / max(gamma, 1e-6)
    # LUT
    table = np.array([(i/255.0) ** inv * 255 for i in range(256)]).astype('uint8')
    if img.ndim == 2:
        return cv2.LUT(img, table)
    else:
        return cv2.LUT(img, table)

def contrast_stretch(img):
    # Estiramiento lineal canal a canal
    if img.ndim == 2:
        p2, p98 = np.percentile(img, (2, 98))
        out = exposure.rescale_intensity(img, in_range=(p2, p98), out_range=(0,255)).astype(np.uint8)
        return out
    else:
        out = np.zeros_like(img)
        for c in range(3):
            ch = img[:,:,c]
            p2, p98 = np.percentile(ch, (2, 98))
            out[:,:,c] = exposure.rescale_intensity(ch, in_range=(p2, p98), out_range=(0,255)).astype(np.uint8)
        return out

def equalize_global(img):
    if img.ndim == 2:
        return cv2.equalizeHist(img)
    else:
        # Equalización en Y del espacio YCrCb
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        ycrcb[:,:,0] = cv2.equalizeHist(ycrcb[:,:,0])
        return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)

def equalize_clahe(img, clip=2.0, tile=8):
    clahe = cv2.createCLAHE(clipLimit=clip, tileGridSize=(tile,tile))
    if img.ndim == 2:
        return clahe.apply(img)
    else:
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l,a,b = cv2.split(lab)
        l2 = clahe.apply(l)
        lab2 = cv2.merge([l2,a,b])
        return cv2.cvtColor(lab2, cv2.COLOR_LAB2BGR)