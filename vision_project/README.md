# 🎯 Vision Project — Video Logo Overlay

## ✅ Goal
Overlay a logo (`logo.png`) on each frame of a video (`video.mp4`). Options:
- 📍 position: `top-right` / `bottom-right`
- 🟠 opacity: `--alpha` (0.0..1.0)
- ⚙️ mode: `single` ou `multi` (multiprocessing)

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

## 🚀 Local Usage Examples
Create a Conda environment and install the dependencies:
```bash
conda create -n vision python=3.10 -y
conda activate vision
pip install -r requirements.txt
```

🎬 Run in single-process mode:
```bash
python -m src.main --input data/video.mp4 --logo data/logo.png --output output/out_single.mp4 --position top-right --alpha 0.8 --mode single
```

⚡ Run in multiprocessing mode:
```bash
python -m src.main --input data/video.mp4 --logo data/logo.png --output output/out_multi.mp4 --position bottom-right --alpha 0.6 --mode multi --workers 4
```

## 🐳 Docker
Build the image:
```bash
docker build -t vision-logo .
```

Run with mounted directories (Windows Command Prompt):
```bash
docker run --rm -v %cd%/data:/app/data -v %cd%/output:/app/output vision-logo -i data/video.mp4 -l data/logo.png -o output/out_docker.mp4 -p top-right -a 0.7 -m single
```

PowerShell:
```powershell
docker run --rm -v $(pwd)/data:/app/data -v $(pwd)/output:/app/output vision-logo -i data/video.mp4 -l data/logo.png -o output/out_docker.mp4 -p top-right -a 0.7 -m single
```

## 📋 Deliverables
- ✅ Working script (`src/`)
- ✅ Video with logo overlay (`output/`)
- ✅ Dockerfile + README

## 📝 Documentation

### 🔎 Overview
This project overlays a PNG logo, optionally with an alpha channel, on every frame of an MP4 video. Run it in single-process mode or use multiprocessing to process frames in parallel.

### 🗂️ Key Files
- `src/main.py` : CLI entry point. It accepts the following arguments:
  - `--input` / `-i` : path to the input MP4 (required)
  - `--logo` / `-l` : path to the PNG logo (required)
  - `--output` / `-o` : output file (default: `output/with_logo.mp4`)
  - `--position` / `-p` : logo position (`top-right` ou `bottom-right`)
  - `--alpha` / `-a` : overall logo opacity (0.0..1.0)
  - `--mode` / `-m` : `single` ou `multi` (default: `single`)
  - `--workers` : worker count for `multi` mode (optional)
  - `--margin` : margin in pixels from the frame edges

- `src/video_processor.py` : video-processing logic.
  - `overlay_logo_on_frame(frame, logo_bgr, logo_alpha, position, alpha, margin)` : overlays the logo on a frame and returns the composite.
  - `process_single(input_video_path, logo_path, output_path, ...)` : reads the video frame by frame, overlays the logo, and writes the output video.
  - `process_multi(...)` : loads all frames into memory, processes them in parallel with `multiprocessing.Pool`, and combines the frames into the output video.

- `src/utils.py` : image and positioning utilities.
  - `load_logo(path)` : loads the logo and returns `(logo_bgr, logo_alpha_or_None)`.
  - `resize_logo_to_frame(logo_bgr, logo_alpha, frame_w)` : resizes the logo relative to the frame width using a configurable ratio.
  - `compute_position(frame_shape, logo_shape, position, margin)` : computes the `(x,y)` coordinates for the logo.

### 🐳 Docker Notes
- The `Dockerfile` sets `ENV PYTHONPATH=/app/src` and copies `src/` into `/app/src`, enabling absolute imports such as `from video_processor import ...` and `from utils import ...`.
- The entry point is `python -m main`. The imports resolve from the directory added to `PYTHONPATH` through the absolute imports in `src/`.
