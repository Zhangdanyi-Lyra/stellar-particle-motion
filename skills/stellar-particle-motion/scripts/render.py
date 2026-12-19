#!/usr/bin/env python3
"""Export the original Stellar V4 canvas, with optional launch settings."""
import argparse
from html import escape
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "assets" / "Stellar-v4-BlueGreen.html"


def render(options):
    source = SOURCE.read_bytes().decode("utf-8")

    def change(old, new, count=1):
        nonlocal source
        if source.count(old) != count:
            raise ValueError("The V4 template changed. Check the export settings before generating a file.")
        source = source.replace(old, new)

    title = "Stellar IV · 恒星与流云 · 蓝绿点阵"
    if options.mode == "silver":
        change('<main id="stage">', '<main id="stage" class="silver">')
        change('R 重播蓝绿版', 'R 重播银白版')
        change('aria-label="切换到银白粒子"', 'aria-label="切换到蓝绿点阵"')
        change('id="caption">银白粒子', 'id="caption">蓝绿点阵')
        change('let matrix=true;', 'let matrix=false;')
        change('setMode(true);', 'setMode(false);', 2)
        title = "Stellar IV · 恒星与流云 · 银白粒子"
    if options.no_hud:
        change('overlay=true', 'overlay=false', 2)
    if options.no_grid:
        change('system.render(clock,{compact:narrow.matches,matrix})',
               'system.render(clock,{compact:narrow.matches,matrix,grid:false})')
    if options.speed != 1:
        # Keep the source timeline, orbit phases and tap envelopes in the same time base.
        speed = repr(options.speed)
        change('clock+=dt;', 'clock+=dt*' + speed + ';')
        change('clock-previous>=.026', 'clock-previous>=.026*' + speed)
    # Insert user-provided text last so it cannot alter template matches.
    if options.title is not None or options.mode != "bluegreen":
        label = escape(options.title or title)
        change('<title>Stellar IV · 恒星与流云 · 蓝绿点阵</title>', '<title>' + label + '</title>')
    return source.encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="destination .html file")
    parser.add_argument("--mode", choices=["bluegreen", "silver"], default="bluegreen")
    parser.add_argument("--speed", type=float, default=1, help="playback multiplier, 0.25 to 3")
    parser.add_argument("--no-hud", action="store_true", help="start with tracking labels off (M toggles)")
    parser.add_argument("--no-grid", action="store_true", help="hide background grid in blue-green mode")
    parser.add_argument("--title", help="browser tab title")
    parser.add_argument("--force", action="store_true", help="replace a previous export")
    args = parser.parse_args()
    if not 0.25 <= args.speed <= 3:
        parser.error("speed must be between 0.25 and 3")
    out = args.output.expanduser()
    if out.suffix.lower() != ".html":
        parser.error("choose a filename ending in .html")
    try:
        if out.resolve() == SOURCE.resolve() or (out.exists() and out.samefile(SOURCE)):
            parser.error("choose a destination other than the built-in template")
        if out.is_symlink():
            parser.error("choose a regular file instead of a symlink")
        data = render(args)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("wb" if args.force else "xb") as target:
            target.write(data)
    except FileExistsError:
        parser.error("file exists, choose a new name or use --force")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"{out.resolve()}  ·  {args.mode}  ·  {12 / args.speed:g} s")


if __name__ == "__main__":
    main()
