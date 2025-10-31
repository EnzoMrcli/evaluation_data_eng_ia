# src/video_processor.py
import cv2
import numpy as np

# Support package-relative and top-level imports so the module can be run
# both as a package (python -m src.main) and as a script (python src/main.py)
try:
    from .utils import load_logo, resize_logo_to_frame, compute_position
except Exception:
    from utils import load_logo, resize_logo_to_frame, compute_position
from multiprocessing import Pool, cpu_count
from tqdm import tqdm


def overlay_logo_on_frame(frame, logo_bgr, logo_alpha, position="top-right", alpha=1.0, margin=10):
    """
    Retourne la frame avec le logo superposé.
    - logo_bgr: image BGR du logo
    - logo_alpha: None ou masque alpha (0–255)
    - alpha: transparence globale (0.0–1.0)
    """
    fh, fw = frame.shape[:2]
    logo_bgr, logo_alpha = resize_logo_to_frame(logo_bgr, logo_alpha, fw)

    lh, lw = logo_bgr.shape[:2]
    x, y = compute_position(frame.shape, logo_bgr.shape, position, margin=margin)

    roi = frame[y:y+lh, x:x+lw]

    # Ajuster si bord dépassé
    if roi.shape[0] != lh or roi.shape[1] != lw:
        min_h, min_w = min(roi.shape[0], lh), min(roi.shape[1], lw)
        roi = frame[y:y+min_h, x:x+min_w]
        logo_crop = logo_bgr[:min_h, :min_w]
        alpha_mask = logo_alpha[:min_h, :min_w] if logo_alpha is not None else None
    else:
        logo_crop = logo_bgr
        alpha_mask = logo_alpha

    # Fusion alpha
    roi_f, logo_f = roi.astype(float), logo_crop.astype(float)
    if alpha_mask is not None:
        mask = (alpha_mask.astype(float) / 255.0) * alpha
        mask = np.repeat(mask[:, :, np.newaxis], 3, axis=2)
    else:
        mask = np.full(logo_f.shape, alpha, dtype=float)

    blended = (logo_f * mask + roi_f * (1.0 - mask)).astype(np.uint8)
    out = frame.copy()
    out[y:y+blended.shape[0], x:x+blended.shape[1]] = blended
    return out


def process_single(input_video_path, logo_path, output_path,
                   position="top-right", alpha=1.0, margin=10):
    """Traitement single-process."""
    cap = cv2.VideoCapture(input_video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Impossible d'ouvrir la vidéo: {input_video_path}")

    # Codec universel MP4
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    logo_bgr, logo_alpha = load_logo(logo_path)
    logo_bgr, logo_alpha = resize_logo_to_frame(logo_bgr, logo_alpha, w)

    out = cv2.VideoWriter(output_path, fourcc, fps, (w, h))
    if not out.isOpened():
        raise RuntimeError("Impossible d'initialiser le VideoWriter. Vérifie le codec ou les permissions.")

    pbar = tqdm(total=total, desc="Traitement (single-process)", unit="frame")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        framed = overlay_logo_on_frame(frame, logo_bgr, logo_alpha,
                                       position=position, alpha=alpha, margin=margin)
        out.write(framed)
        pbar.update(1)
    pbar.close()
    cap.release()
    out.release()


def _process_frame_worker(args):
    """Worker pour multiprocessing."""
    idx, frame, logo_bgr, logo_alpha, position, alpha, margin = args
    result = overlay_logo_on_frame(frame, logo_bgr, logo_alpha,
                                   position=position, alpha=alpha, margin=margin)
    return idx, result


def process_multi(input_video_path, logo_path, output_path,
                  position="top-right", alpha=1.0, workers=None, margin=10):
    """Traitement multi-process."""
    cap = cv2.VideoCapture(input_video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Impossible d'ouvrir la vidéo: {input_video_path}")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    frames = []
    for _ in range(total):
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()

    logo_bgr, logo_alpha = load_logo(logo_path)
    logo_bgr, logo_alpha = resize_logo_to_frame(logo_bgr, logo_alpha, w)
    workers = workers or max(1, cpu_count() - 1)

    args_iter = [
        (i, frames[i], logo_bgr, logo_alpha, position, alpha, margin)
        for i in range(len(frames))
    ]

    out_frames = [None] * len(frames)
    with Pool(processes=workers) as pool:
        for idx, res in tqdm(pool.imap_unordered(_process_frame_worker, args_iter),
                             total=len(frames), desc=f"Traitement (multi-process, {workers} workers)", unit="frame"):
            out_frames[idx] = res

    out = cv2.VideoWriter(output_path, fourcc, fps, (w, h))
    if not out.isOpened():
        raise RuntimeError("Impossible d'initialiser le VideoWriter. Vérifie le codec ou les permissions.")

    for f in out_frames:
        out.write(f)
    out.release()
