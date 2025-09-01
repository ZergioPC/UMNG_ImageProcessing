import numpy as np
from modules.Utils import *

def add_gaussian_noise(img, mean=0.0, sigma=10.0):
    if img.dtype != np.uint8:
        img = ensure_uint8(img)
    gauss = np.random.normal(mean, sigma, img.shape)
    noisy = img.astype(np.float32) + gauss
    return ensure_uint8(noisy)

def add_salt_pepper_noise(img, amount=0.02, s_vs_p=0.5):
    out = img.copy()
    num = np.ceil(amount * img.size)
    # Sal
    num_salt = int(np.ceil(num * s_vs_p))
    coords = [np.random.randint(0, i - 1, num_salt) for i in img.shape[:2]]
    if img.ndim == 2:
        out[coords[0], coords[1]] = 255
    else:
        out[coords[0], coords[1], :] = 255
    # Pimienta
    num_pepper = int(np.ceil(num * (1.0 - s_vs_p)))
    coords = [np.random.randint(0, i - 1, num_pepper) for i in img.shape[:2]]
    if img.ndim == 2:
        out[coords[0], coords[1]] = 0
    else:
        out[coords[0], coords[1], :] = 0
    return out

def add_luminance_noise(img, sigma=0.1):
    # Ruido multiplicativo (speckle): I' = I + I * n, n~N(0, sigma)
    if img.dtype != np.float32:
        img_f = img.astype(np.float32)/255.0
    else:
        img_f = img
    noise = np.random.normal(0, sigma, img_f.shape).astype(np.float32)
    out = img_f + img_f * noise
    out = np.clip(out, 0, 1)
    return (out*255).astype(np.uint8)