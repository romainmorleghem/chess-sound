"""Rend les séquences d'un épisode dans l'ordre et les assemble en une vidéo.

    python3 render.py 00                 # 480p  -> media/qft/ep00/qft_ep00_480p15.mp4
    python3 render.py 00 -q f            # 1080p30 final
    python3 render.py 00 --only s02      # re-rendre une séquence, puis réassembler
    python3 render.py 00 --frames s02    # une image PNG toutes les 4 s de cette séquence (contrôle visuel)
    QC_CHECK=1 python3 render.py 00      # + journal des textes hors cadre / qui se chevauchent (/tmp/claude-0/qft_qc.log)

Chaque épisode epNN/ contient episode.py (TITLE, SEQUENCE = [(fichier, Scène), ...]) et scenes/.
"""
import argparse
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
QUALITY = {"f": "1080p30", "l": "480p15", "m": "720p30", "h": "1080p60", "k": "2160p60"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ep", help="numéro d'épisode, ex. 00")
    ap.add_argument("-q", default="l", choices=QUALITY)
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--frames", nargs="*", default=None)
    a = ap.parse_args()
    ep = HERE / f"ep{a.ep}"
    spec = importlib.util.spec_from_file_location("episode", ep / "episode.py")
    E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
    media = ROOT / "media" / "qft" / f"ep{a.ep}"
    folder = QUALITY[a.q]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join([str(HERE / "common"), str(ROOT / "video"),
                                                       os.environ.get("PYTHONPATH", "")]))
    parts = []
    for f, scene in E.SEQUENCE:
        if not (ep / "scenes" / f"{f}.py").exists():
            continue
        out = media / "videos" / f / folder / f"{scene}.mp4"
        todo = not a.no_render and (a.only is None or any(f.startswith(o) for o in a.only))
        if todo or not out.exists():
            print(f"--> {f}.{scene} [{folder}]", flush=True)
            qflag = ["-r", "1920,1080", "--fps", "30"] if a.q == "f" else [f"-q{a.q}"]
            subprocess.run([sys.executable, "-m", "manim", "-v", "ERROR", "--progress_bar", "none", *qflag, "--media_dir", str(media),
                            str(ep / "scenes" / f"{f}.py"), scene], check=True, cwd=ep / "scenes", env=env)
        parts.append(out)
        if a.frames is not None and any(f.startswith(o) for o in a.frames):
            fr = media / "frames" / f
            fr.mkdir(parents=True, exist_ok=True)
            for old in fr.glob("*.png"):
                old.unlink()
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "fps=1/4",
                            str(fr / "%03d.png")], check=True)
    lst = media / f"qft_ep{a.ep}_{folder}.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    final = media / f"qft_ep{a.ep}_{folder}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-c", "copy", str(final)], check=True)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(final)],
                         capture_output=True, text=True).stdout.strip()
    print(f"Épisode {a.ep} « {E.TITLE} » : {final} ({float(dur or 0) / 60:.1f} min)")


if __name__ == "__main__":
    sys.exit(main())
