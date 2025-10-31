import argparse
import os

# Support running both as a package (python -m src.main) and as a script
# (python src/main.py or in some Docker setups). Try a package-relative
# import first, then fall back to a top-level import.
try:
    from .video_processor import process_single, process_multi
except Exception:
    # ImportError / ValueError when executed as a script: fallback
    from video_processor import process_single, process_multi

def parse_args():
    p = argparse.ArgumentParser("Video logo overlay")
    p.add_argument("--input", "-i", required=True, help="Chemin de la vidéo d'entrée (mp4)")
    p.add_argument("--logo", "-l", required=True, help="Chemin du logo (png)")
    p.add_argument("--output", "-o", default="output/with_logo.mp4", help="Fichier vidéo de sortie")
    p.add_argument("--position", "-p", default="top-right", choices=["top-right", "bottom-right"], help="Position du logo")
    p.add_argument("--alpha", "-a", type=float, default=1.0, help="Transparence du logo (0.0..1.0)")
    p.add_argument("--mode", "-m", choices=["single", "multi"], default="single", help="Mode de traitement")
    p.add_argument("--workers", type=int, default=None, help="Nombre de workers si mode multi (default = cpu_count()-1)")
    p.add_argument("--margin", type=int, default=10, help="Marge en pixels depuis les bords")
    return p.parse_args()

def main():
    args = parse_args()

    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)

    if args.mode == "single":
        print("Mode single-processing")
        process_single(args.input, args.logo, args.output, position=args.position, alpha=args.alpha, margin=args.margin)
    else:
        print(f"Mode multi-processing (workers={args.workers})")
        process_multi(args.input, args.logo, args.output, position=args.position, alpha=args.alpha, workers=args.workers, margin=args.margin)

    print(f"Fini. Vidéo générée: {args.output}")

if __name__ == "__main__":
    main()
