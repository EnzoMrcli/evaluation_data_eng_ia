import cv2
import numpy as np

def load_logo(path, max_width_ratio=0.2):
    """
    Charge le logo en conservant le canal alpha si présent.
    Redimensionne si le logo est trop large par rapport à la largeur de la frame (max_width_ratio).
    Retourne (logo_bgr, logo_alpha or None)
    """
    logo = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    if logo is None:
        raise FileNotFoundError(f"Logo introuvable : {path}")

    # séparer canaux
    if logo.shape[2] == 4:
        logo_bgr = logo[:, :, :3]
        logo_alpha = logo[:, :, 3]
    else:
        logo_bgr = logo
        logo_alpha = None

    return logo_bgr, logo_alpha

def resize_logo_to_frame(logo_bgr, logo_alpha, frame_w, max_width_ratio=0.2):
    """
    Redimensionne logo pour que sa largeur soit au plus max_width_ratio * frame_w.
    """
    h, w = logo_bgr.shape[:2]
    max_w = int(frame_w * max_width_ratio)
    if w > max_w and max_w > 0:
        scale = max_w / float(w)
        new_w = int(w * scale)
        new_h = int(h * scale)
        logo_bgr = cv2.resize(logo_bgr, (new_w, new_h), interpolation=cv2.INTER_AREA)
        if logo_alpha is not None:
            logo_alpha = cv2.resize(logo_alpha, (new_w, new_h), interpolation=cv2.INTER_AREA)
    return logo_bgr, logo_alpha

def compute_position(frame_shape, logo_shape, position="top-right", margin=10):
    """
    Calcule les coordonnées (x,y) du coin supérieur gauche où placer le logo.
    position: "top-right" ou "bottom-right"
    margin: pixel margin depuis les bords
    """
    fh, fw = frame_shape[:2]
    lh, lw = logo_shape[:2]

    x = fw - lw - margin
    if position == "top-right":
        y = margin
    elif position == "bottom-right":
        y = fh - lh - margin
    else:
        raise ValueError(f"Position inconnue: {position}")

    # clamp
    x = max(0, x)
    y = max(0, y)
    return x, y
