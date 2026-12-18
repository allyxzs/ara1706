
import json
import sys

from . import __version__
from .core import DEMO, analyze, grafico_svg
from .web import serve


def print_report(rep: dict) -> None:
    for r in rep["routes"]:
        print(f"{r['name']}: {r['distance_km']} km | gain {r['gain_m']:.0f} m | "
              f"loss {r['loss_m']:.0f} m | steepest {r['steepest_grade_pct']:.1f}% | "
              f"difficulty {r['difficulty']:.1f}/10")
    print(f"gear packed {rep['gear_kg']:.2f} kg | essentials "
          f"{rep['essentials_packed']}/{rep['essentials_total']} | "
          f"missing: {', '.join(rep['missing']) or 'none'}")


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print("usage: ara1706 <demo|notebook <file.json>|grafico [out.svg]|serve|--version>",
              file=sys.stderr)
        return 1
    cmd = args[0]
    if cmd in ("--version", "version"):
        print(f"ara1706 {__version__}")
    elif cmd == "demo":
        print_report(analyze(DEMO))
    elif cmd == "notebook":
        if len(args) < 2:
            print("usage: ara1706 notebook <file.json>", file=sys.stderr)
            return 1
        with open(args[1], encoding="utf-8") as fh:
            print_report(analyze(json.load(fh)))
    elif cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8") as fh:
                fh.write(svg)
            print("wrote", args[1])
        else:
            sys.stdout.write(svg)
    elif cmd == "serve":
        serve()
    else:
        print("usage: ara1706 <demo|notebook <file.json>|grafico [out.svg]|serve|--version>",
              file=sys.stderr)
        return 1
    return 0
