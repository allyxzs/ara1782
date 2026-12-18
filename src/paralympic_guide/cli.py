"""CLI: demo | guide <file.json> | grafico [path] | serve | --version [--lang en|pt|es]."""
import json, sys
from .core import compute, DEMO, grafico_svg, LABELS, SLOGANS
def format_result(r, lang="en"):
    lines = [f"ARA 1782 {SLOGANS.get(lang, SLOGANS['en'])}"]
    lines += [f"{LABELS.get(m['k'], m['k'])}: {m['v']}" for m in r["stats"]]
    lines += [f"- {i['title']} ({i['tag']}) — {i['sub']}" for i in r["items"]]
    lines += [f"* {LABELS.get(x, x)}" for x in r["notes"]]
    return "\n".join(lines)
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv); lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i+1] if i+1 < len(args) else "en"; del args[i:i+2]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"): print("ara1782 1.0.0")
        elif cmd == "demo": print(format_result(compute(DEMO), lang))
        elif cmd == "guide":
            if len(args) < 2: print("usage: ara1782 guide <file.json>", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as f: data = json.load(f)
            print(format_result(compute(data), lang))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as f: f.write(svg)
            else: sys.stdout.write(svg)
        elif cmd == "serve":
            from .server import serve; serve()
        else:
            print(f"unknown command: {cmd} (demo|guide|grafico|serve|--version)", file=sys.stderr); return 2
    except Exception as e:
        print(f"error: {e}", file=sys.stderr); return 2
    return 0
