import cv2
import numpy as np

def apply_filter(img, kind='Promedio', ksize=3, sigma=1.0):
    if kind == 'Promedio':
        k = (ksize, ksize)
        return cv2.blur(img, k)
    if kind == 'Gaussiano':
        k = (ksize, ksize)
        return cv2.GaussianBlur(img, k, sigma)
    if kind == 'Mediana':
        return cv2.medianBlur(img, ksize)
    if kind == 'Bilateral':
        # d: diámetro del vecindario; usar ksize como aproximación
        d = max(ksize, 3)
        return cv2.bilateralFilter(img, d, np.floor(sigma*50), np.floor(sigma*50))
    raise ValueError('Filtro no soportado')

