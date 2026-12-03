"""Vérifie la prononciation : extrait toute la narration d'un épisode et affiche, pour chaque terme technique ou nom
propre, la phonétique (IPA) réellement envoyée à Kokoro (dictionnaire qc.IPA compris).

    python3 qft/prototypes/pronounce_check.py 00            # termes « techniques » seulement
    python3 qft/prototypes/pronounce_check.py 00 --all      # tous les mots de plus de 3 lettres
"""
import ast
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "video"
sys.path[:0] = [str(HERE / "common"), str(HERE.parents[1] / "video")]
import qc  # noqa: E402
from common import narrative as nar  # noqa: E402

COMMON = set("""the and that this with from they their there then than what which when where while each every into only
also just like more most much very some same such over under your have been being were will would could should about
after before again against because between through during without within other another these those first second third
number numbers point points value values field fields space time light speed change changes moves move along know
little whole things thing simply makes make made look looks here once twice still both else never always picture""".split())
TECH = re.compile(r"[A-Z]|-|ian\b|ics\b|tion\b|ity\b|ola\b|metre|meter|vector|tensor|spinor|scalar|quant|photon|electron"
                  r"|quark|delta|alpha|gamma|lambda|omega|epsilon|phi\b|psi\b|eta\b|mu\b|nu\b|sinh|cosh|tanh")


def narration(ep):
    for f in sorted((HERE / f"ep{ep}" / "scenes").glob("s*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, ast.Call) and getattr(node.func, "attr", "") in ("say", "during", "voice", "say_as"):
                kw = {k.arg: k.value for k in node.keywords}
                args = [a for a in node.args if isinstance(a, ast.Constant) and isinstance(a.value, str)]
                src = kw.get("speech") or (args[-1] if node.func.attr == "say_as" else (args[0] if args else None))
                if isinstance(src, ast.Constant):
                    yield f.stem, nar.spoken(src.value)


def main():
    ep = sys.argv[1]
    k = nar._engine()
    words = {}
    for stem, text in narration(ep):
        for w in re.findall(r"[A-Za-z][A-Za-z'\-]*", text):
            words.setdefault(w, stem)
    sel = [w for w in words if len(w) > 3 and ("--all" in sys.argv or (w.lower() not in COMMON and TECH.search(w)))]
    for w in sorted(sel, key=str.lower):
        ipa = qc.IPA.get(w) or k.tokenizer.phonemize(w, "en-us")
        tag = "dico" if w in qc.IPA else ""
        print(f"{w:<22s} {ipa:<26s} {tag:<5s} {words[w]}")


if __name__ == "__main__":
    main()
