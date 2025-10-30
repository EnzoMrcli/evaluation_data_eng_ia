# 🎯 Vision Project — Superposition de logo sur vidéo

## ✅ But
Superposer un logo (`logo.png`) sur chaque frame d'une vidéo (`video.mp4`). Options :
- 📍 position : `top-right` / `bottom-right`
- 🟠 transparence : `--alpha` (0.0..1.0)
- ⚙️ mode : `single` ou `multi` (multiprocessing)

## 📁 Structure
```
vision_project/
├── src/ (code)
├── data/
│   ├── video.mp4
	│   └── logo.png
├── output/
├── requirements.txt
├── Dockerfile
└── README.md
```

## 🚀 Exemples d'utilisation (local)
Configurer un env conda puis installer dépendances :
```bash
conda create -n vision python=3.10 -y
conda activate vision
pip install -r requirements.txt
```

🎬 Lancer en single-process :
```bash
python -m src.main --input data/video.mp4 --logo data/logo.png --output output/out_single.mp4 --position top-right --alpha 0.8 --mode single
```

⚡ Lancer en multi-process :
```bash
python -m src.main --input data/video.mp4 --logo data/logo.png --output output/out_multi.mp4 --position bottom-right --alpha 0.6 --mode multi --workers 4
```

## 🐳 Avec Docker
Construire l'image :
```bash
docker build -t vision-logo .
```

Exécuter (monter dossiers si souhaité) (cmd) :
```bash
docker run --rm -v %cd%/data:/app/data -v %cd%/output:/app/output vision-logo -i data/video.mp4 -l data/logo.png -o output/out_docker.mp4 -p top-right -a 0.7 -m single
```

(PowerShell) :
```powershell
docker run --rm -v $(pwd)/data:/app/data -v $(pwd)/output:/app/output vision-logo -i data/video.mp4 -l data/logo.png -o output/out_docker.mp4 -p top-right -a 0.7 -m single
```

## 📋 Checklist livrables
- ✅ Script opérationnel (`src/`)
- ✅ Vidéo avec logo (`output/`)
- ✅ Dockerfile + README

## 📝 Documentation

### 🔎 Résumé
Ce projet superpose un logo (PNG, optionnellement avec canal alpha) sur chaque frame d'une vidéo MP4. Le traitement peut se faire en mode unique (single) ou en mode multi-process (multi) pour paralléliser l'opération.

### 🗂️ Fichiers principaux
- `src/main.py` : point d'entrée CLI. Parse les arguments suivants :
  - `--input` / `-i` : chemin de la vidéo d'entrée (mp4) (obligatoire)
  - `--logo` / `-l` : chemin du logo (png) (obligatoire)
  - `--output` / `-o` : fichier de sortie (défaut `output/with_logo.mp4`)
  - `--position` / `-p` : position du logo (`top-right` ou `bottom-right`)
  - `--alpha` / `-a` : transparence globale du logo (0.0..1.0)
  - `--mode` / `-m` : `single` ou `multi` (défaut `single`)
  - `--workers` : nombre de workers pour le mode `multi` (optionnel)
  - `--margin` : marge en pixels depuis les bords

- `src/video_processor.py` : logique de traitement vidéo.
  - `overlay_logo_on_frame(frame, logo_bgr, logo_alpha, position, alpha, margin)` : applique le logo sur une frame et retourne la frame fusionnée.
  - `process_single(input_video_path, logo_path, output_path, ...)` : parcourt la vidéo frame par frame, applique le logo puis écrit la vidéo de sortie.
  - `process_multi(...)` : lit toutes les frames en mémoire, parallélise le traitement via `multiprocessing.Pool` et recombine les frames pour écrire la vidéo.

- `src/utils.py` : utilitaires image/position.
  - `load_logo(path)` : charge le logo et retourne `(logo_bgr, logo_alpha_or_None)`.
  - `resize_logo_to_frame(logo_bgr, logo_alpha, frame_w)` : redimensionne le logo selon la largeur de la frame (ratio configurable).
  - `compute_position(frame_shape, logo_shape, position, margin)` : calcule les coordonnées `(x,y)` pour placer le logo.

### 🐳 Notes Docker
- Le `Dockerfile` définit `ENV PYTHONPATH=/app/src` et copie le contenu de `src/` vers `/app/src`. Cela permet d'utiliser des imports absolus comme `from video_processor import ...` et `from utils import ...` dans le code.
- L'ENTRYPOINT est `python -m main`, donc l'importation doit fonctionner depuis le répertoire ajouté à `PYTHONPATH` (c'est pour cela que le projet utilise des imports absolus dans `src`).