"""Draws the animated pixel room for the profile README.

Usage: uv run scripts/make_room.py
Writes assets/room.svg. No dependencies.
Edit NAME, TERMINAL, CRATES or BOOKS and run it again.
"""

import random
from pathlib import Path

NAME = "FELIX-VMC"
# (text, is_command). Commands are typed, output appears at once. Max 22 characters.
TERMINAL = [
    ("$ whoami", True),
    ("Felix. AI experiments.", False),
    ("$ agents --run", True),
    ("[x] plan  [x] build", False),
    ("[x] test  [x] ship", False),
    ("$ ", True),
]
CRATES = [("PLAN", "#5fb3f9"), ("BUILD", "#f2a65a"), ("TEST", "#c792ea"), ("SHIP", "#6fd08c")]
BOOKS = [("PY", "#3f7cac", 17), ("TS", "#2f5fa8", 15), ("JS", "#d9a514", 16), ("HTML", "#c8553d", 19)]

W, H = 280, 130

COLORS = {
    "wall": "#12141f", "stripe": "#151826", "floor": "#251b1c", "board": "#1d1516", "skirting": "#35251f",
    "wood": "#5f3f2a", "wood_dark": "#432c1d", "frame": "#090a12", "sky": "#0a122b", "city": "#04070f",
    "lit": "#ffd978", "neon": "#f0b45c", "glow": "#e08a2e", "glow_opacity": "0.55", "halo": "#6fd3ff",
    "halo_opacity": "0.14", "zzz": "#aab2d5",
}

# 3x5 font, one string per glyph, rows separated by "/".
SMALL = {
    "A": ".#./#.#/###/#.#/#.#", "B": "##./#.#/##./#.#/##.", "C": ".##/#../#../#../.##",
    "D": "##./#.#/#.#/#.#/##.", "E": "###/#../##./#../###", "F": "###/#../##./#../#..",
    "G": ".##/#../#.#/#.#/.##", "H": "#.#/#.#/###/#.#/#.#", "I": "###/.#./.#./.#./###",
    "J": "..#/..#/..#/#.#/.#.", "K": "#.#/#.#/##./#.#/#.#", "L": "#../#../#../#../###",
    "M": "#.#/###/###/#.#/#.#", "N": "##./#.#/#.#/#.#/#.#", "O": ".#./#.#/#.#/#.#/.#.",
    "P": "##./#.#/##./#../#..", "Q": ".#./#.#/#.#/.#./..#", "R": "##./#.#/##./#.#/#.#",
    "S": ".##/#../.#./..#/##.", "T": "###/.#./.#./.#./.#.", "U": "#.#/#.#/#.#/#.#/###",
    "V": "#.#/#.#/#.#/#.#/.#.", "W": "#.#/#.#/###/###/#.#", "X": "#.#/#.#/.#./#.#/#.#",
    "Y": "#.#/#.#/.#./.#./.#.", "Z": "###/..#/.#./#../###", " ": ".../.../.../.../...",
    "$": ".##/##./.##/##./.#.", ".": ".../.../.../.../.#.", "-": ".../.../###/.../...",
    "[": "##./#../#../#../##.", "]": ".##/..#/..#/..#/.##",
}  # fmt: skip

# 5x8 font for the terminal: five columns per glyph as hex bytes, lowest bit on top.
FINE = {
    " ": "0000000000", "$": "242A7F2A12", "-": "0808080808", ".": "0000606000", ",": "0080703000", ":": "0000140000",
    "/": "2010080402", ">": "0041221408", "_": "4040404040", "[": "007F414141", "]": "004141417F", "0": "3E5149453E",
    "1": "00427F4000", "2": "7249494946", "3": "2141494D33", "4": "1814127F10", "5": "2745454539", "6": "3C4A494931",
    "7": "4121110907", "8": "3649494936", "9": "464949291E", "A": "7C1211127C", "B": "7F49494936", "C": "3E41414122",
    "D": "7F4141413E", "E": "7F49494941", "F": "7F09090901", "G": "3E41415173", "H": "7F0808087F", "I": "00417F4100",
    "J": "2040413F01", "K": "7F08142241", "L": "7F40404040", "M": "7F021C027F", "N": "7F0408107F", "O": "3E4141413E",
    "P": "7F09090906", "Q": "3E4151215E", "R": "7F09192946", "S": "2649494932", "T": "03017F0103", "U": "3F4040403F",
    "V": "1F2040201F", "W": "3F4038403F", "X": "6314081463", "Y": "0304780403", "Z": "6159494D43", "a": "2054547840",
    "b": "7F28444438", "c": "3844444428", "d": "384444287F", "e": "3854545418", "f": "00087E0902", "g": "18A4A49C78",
    "h": "7F08040478", "i": "00447D4000", "j": "2040403D00", "k": "7F10284400", "l": "00417F4000", "m": "7C04780478",
    "n": "7C08040478", "o": "3844444438", "p": "FC18242418", "q": "18242418FC", "r": "7C08040408", "s": "4854545424",
    "t": "04043F4424", "u": "3C4040207C", "v": "1C2040201C", "w": "3C4030403C", "x": "4428102844", "y": "4C9090907C",
    "z": "4464544C44",
}  # fmt: skip

# 5x7 font for the neon sign, only the letters the sign needs.
BIG = {
    "F": "#####/#..../#..../####./#..../#..../#....", "E": "#####/#..../#..../####./#..../#..../#####",
    "L": "#..../#..../#..../#..../#..../#..../#####", "I": "#####/..#../..#../..#../..#../..#../#####",
    "X": "#...#/#...#/.#.#./..#../.#.#./#...#/#...#", "-": "...../...../...../.###./...../...../.....",
    "V": "#...#/#...#/#...#/.#.#./.#.#./.#.#./..#..", "M": "#...#/##.##/#.#.#/#.#.#/#...#/#...#/#...#",
    "C": ".####/#..../#..../#..../#..../#..../.####",
}  # fmt: skip

CAT = """
...............O...O
...............OO.OO
....OOOOOOOOOO.OOOOO
..OOOSOOSOOSOOOOKOKO
.OOOOSOOSOOSOOOOOPOO
.OOOOOOOOOOOOOOOOOO.
.OOOOOOOOOOOOOOOOO..
.OOWWOOOOOOOOWWOO...
"""
ROBOT = """
B.BBBBBB.B
B.BEDDEB.B
B.BBBBBB.B
BBBBBBBBBB
..BBDDBB..
..BBBBBB..
"""
MUG = """
LLLLLLLL..
LKKKKKKL..
MMMMMMMMMM
MMWWWWMM.M
MMWWWWMM.M
MMMMMMMMMM
MMMMMMMM..
.DDDDDD...
"""
WISP = """
.S
.S
S.
S.
.S
.S
S.
"""
PLANT = """
.........G..........
....GG..GG..GG......
.....GG.GG.GG....G..
..G...GGGG.G...GG...
...GG..GGGG...GG....
....GG..GG..GGG.....
.....GGGGG.GG.......
.......GGGGG........
........GG..........
....RRRRRRRRRRR.....
....RRRRRRRRRRR.....
.....TTTTTTTTT......
.....TTTTTTTTT......
.....TTTTTTTTT......
.....TTTTTTTTT......
......TTTTTTT.......
"""


def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{" " + extra if extra else ""}/>'


def pixels(cells, fill, scale=1):
    """One path for a set of (x, y) cells, with horizontal runs merged."""
    d, cells = [], set(cells)
    for x, y in sorted(cells, key=lambda c: (c[1], c[0])):
        if (x - 1, y) in cells:
            continue
        run = 1
        while (x + run, y) in cells:
            run += 1
        d.append(f"M{x * scale} {y * scale}h{run * scale}v{scale}h-{run * scale}z")
    return f'<path fill="{fill}" d="{"".join(d)}"/>'


def text_cells(text, font=SMALL):
    advance = 4 if font is SMALL else 6
    return [
        (i * advance + col, row)
        for i, char in enumerate(text)
        for row, line in enumerate(font[char].split("/"))
        for col, bit in enumerate(line)
        if bit == "#"
    ]


def write(text, x, y, fill):
    return pixels([(x + cx, y + cy) for cx, cy in text_cells(text.upper())], fill)


def fine(text, x, y, fill):
    """Terminal text in small pixels: 6 columns of 2/3 unit, so 4 units per character."""
    cells = [
        (i * 6 + col, row)
        for i, char in enumerate(text)
        for col, bits in enumerate(bytes.fromhex(FINE[char]))
        for row in range(8)
        if bits >> row & 1
    ]
    return f'<g transform="translate({x},{y}) scale({2 / 3:.5f})">{pixels(cells, fill)}</g>'


def sprite(art, x, y, colors):
    rows = art.strip("\n").split("\n")
    return "".join(
        pixels([(x + c, y + r) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == key], fill)
        for key, fill in colors.items()
    )


def window(t):
    rng = random.Random(7)
    x, y, w, h = 14, 14, 56, 48
    out = [rect(x - 3, y - 3, w + 6, h + 6, t["frame"]), '<g clip-path="url(#pane)">', rect(x, y, w, h, t["sky"])]
    for i in range(22):
        star = rect(x + rng.randrange(w), y + rng.randrange(28), 1, 1, "#dfe6ff",
                    f'class="twinkle" style="animation-delay:-{i * 0.37:.2f}s"')  # fmt: skip
        out.append(star)
    moon = [(cx, cy) for cx in range(12) for cy in range(12)
            if (cx - 5.5) ** 2 + (cy - 5.5) ** 2 < 34 and (cx - 9) ** 2 + (cy - 3.5) ** 2 > 24]  # fmt: skip
    out.append(pixels([(54 + cx, 18 + cy) for cx, cy in moon], "#f6edc8"))
    bx = x
    while bx < x + w:
        bw, bh = rng.randrange(7, 12), rng.randrange(9, 23)
        out.append(rect(bx, y + h - bh, bw, bh, t["city"]))
        for wx in range(bx + 1, bx + bw - 1, 3):
            for wy in range(y + h - bh + 2, y + h - 1, 4):
                if rng.random() < 0.5:
                    blink = f'class="blink" style="animation-delay:-{rng.randrange(20)}s"' if rng.random() < 0.3 else ""
                    out.append(rect(wx, wy, 1, 2, t["lit"], blink))
        bx += bw + 1
    out += ["</g>", rect(x + w // 2 - 1, y, 2, h, t["frame"]), rect(x, y + 24, w, 2, t["frame"])]
    out += [rect(x - 6, y + h + 3, w + 12, 3, t["wood"]), rect(x - 6, y + h + 6, w + 12, 1, t["wood_dark"])]
    return "".join(out)


def sign(t):
    x, y = 87, 7
    body = pixels(text_cells(NAME, BIG), t["neon"], 2)
    halo = pixels(text_cells(NAME, BIG), t["glow"], 2)
    return (
        f'<g transform="translate({x},{y})"><g filter="url(#blur)" opacity="{t["glow_opacity"]}">'
        f'<g class="flicker">{halo}</g></g><g class="flicker">{body}</g></g>'
    )


def monitor(t):
    """Returns the drawing and the keyframes of the typed terminal lines."""
    cycle, now, css = 18.0, 0.8, []
    out = [rect(86, 24, 108, 64, "url(#halo)"), rect(134, 80, 12, 8, "#3a4157"), rect(126, 86, 28, 2, "#4a5270"),
           rect(92, 30, 96, 50, "#4a5270"), rect(94, 32, 92, 46, "#0c1424"), '<g clip-path="url(#screen)">']  # fmt: skip
    for i, (line, typed) in enumerate(TERMINAL):
        if len(line) > 22:
            raise ValueError(f"Terminal line too long: {line!r}")
        y, start = 35 + i * 7, now / cycle * 100
        glyphs = fine(line, 97, y, "#e8ecf8" if typed else "#7ee2a0")
        if typed:
            # A cover in the screen color slides right, one character per step.
            n = len(line)
            now += n * 0.11
            end = now / cycle * 100
            css.append(
                f"@keyframes l{i}{{0%{{transform:translateX(0)}}{start:.2f}%{{transform:translateX(0);"
                f"animation-timing-function:steps({n})}}{end:.2f}%,97%{{transform:translateX({n * 4}px)}}"
                f"97.01%,100%{{transform:translateX(0)}}}}"
            )
            cover = f'<rect x="97" y="{y - 1}" width="{n * 4}" height="7" fill="#0c1424"/>'
            out.append(
                f'<g clip-path="url(#l{i})">{glyphs}<g transform="translate({n * 4},0)" '
                f'style="animation:l{i} {cycle:.0f}s infinite">{cover}</g></g>'
                f'<clipPath id="l{i}"><rect x="97" y="{y - 1}" width="{n * 4}" height="7"/></clipPath>'
            )
            now += 0.5
        else:
            css.append(
                f"@keyframes l{i}{{0%,{start:.2f}%{{opacity:0}}{start + 0.01:.2f}%,97%{{opacity:1}}"
                f"97.01%,100%{{opacity:0}}}}"
            )
            out.append(f'<g style="animation:l{i} {cycle:.0f}s infinite">{glyphs}</g>')
            now += 0.9
    last = len(TERMINAL) - 1
    out.append(f'<g style="animation:cursor {cycle:.0f}s infinite">')
    out.append(rect(97 + len(TERMINAL[last][0]) * 4, 35 + last * 7, 3, 5, "#7ee2a0", 'class="cursor"'))
    out.append("</g></g>")
    css.append(f"@keyframes cursor{{0%,{now / cycle * 100:.2f}%{{opacity:0}}{now / cycle * 100 + 0.01:.2f}%,97%"
               f"{{opacity:1}}97.01%,100%{{opacity:0}}}}")  # fmt: skip
    return "".join(out), "".join(css)


def desk(t):
    out = [rect(78, 88, 140, 4, t["wood"]), rect(78, 92, 140, 2, t["wood_dark"])]
    out += [rect(82, 94, 4, 16, t["wood_dark"]), rect(210, 94, 4, 16, t["wood_dark"])]
    # Coffee mug, left of the monitor. The steam is drawn first, so it rises from behind the rim.
    for i, (x, y) in enumerate(((81, 73), (85, 71))):
        wisp = sprite(WISP, x, y, {"S": t["zzz"]})
        out.append(f'<g class="steam" opacity="0.6" style="animation-delay:-{i * 2.4:.1f}s">{wisp}</g>')
    out.append(sprite(MUG, 80, 80, {"L": "#8fd0dc", "K": "#5a3414", "M": "#4fa3b5", "W": "#f7edd8", "D": "#37798a"}))
    # Cat, asleep, tail over the edge of the desk
    out.append(sprite(CAT, 195, 80, {"O": "#f0a04b", "S": "#c9772b", "K": "#5a3414", "P": "#f7b7a3", "W": "#fff1dc"}))
    out.append(f'<g class="frame-a">{rect(196, 87, 2, 9, "#f0a04b")}{rect(194, 95, 3, 2, "#c9772b")}</g>')
    out.append(f'<g class="frame-b">{rect(196, 87, 2, 9, "#f0a04b")}{rect(197, 95, 3, 2, "#c9772b")}</g>')
    for i in range(3):
        out.append(f'<g class="zzz" style="animation-delay:-{i * 1.6:.1f}s">{write("z", 212, 73, t["zzz"])}</g>')
    return "".join(out)


def shelves(t):
    out = []
    face = [(cx, cy) for cx in range(18) for cy in range(18) if (cx - 8.5) ** 2 + (cy - 8.5) ** 2 < 80]
    out.append(pixels([(238 + cx, 5 + cy) for cx, cy in face], t["frame"]))
    face = [(cx, cy) for cx in range(14) for cy in range(14) if (cx - 6.5) ** 2 + (cy - 6.5) ** 2 < 46]
    out.append(pixels([(240 + cx, 7 + cy) for cx, cy in face], "#f7edd8"))
    out += [rect(246.5, 9, 1, 5, "#33291f"), rect(247, 13.5, 4, 1, "#33291f")]
    out.append(f'<g transform="translate(247,14)"><g class="second">{rect(-0.25, -5, 0.5, 6, "#d9822b")}</g></g>')
    for y in (50, 76):
        out += [rect(222, y, 50, 3, t["wood"]), rect(222, y + 3, 50, 1, t["wood_dark"])]
    x = 225
    for label, color, height in BOOKS:
        out += [rect(x, 50 - height, 8, height, color), rect(x, 50 - height + 1, 8, 1, "#fff", 'opacity="0.35"')]
        # Rotate the label clockwise so it runs down the spine.
        cells = [(x + 2 + 4 - cy - 1, 50 - height + 3 + cx) for cx, cy in text_cells(label)]
        out.append(pixels(cells, "#fff"))
        x += 9
    out.append(rect(x, 38, 4, 12, "#6b5b95"))
    # Lower shelf: stacked books, cactus, game pad
    out += [rect(225, 73, 16, 3, "#6b5b95"), rect(226, 70, 14, 3, "#4f9d69"), rect(225, 67, 13, 3, "#d9a514")]
    out += [rect(247, 63, 3, 8, "#4f9d69"), rect(245, 65, 1, 3, "#4f9d69"), rect(245, 67, 2, 1, "#4f9d69"),
            rect(251, 64, 1, 3, "#4f9d69"), rect(250, 66, 2, 1, "#4f9d69"), rect(245, 71, 7, 5, "#c8553d")]  # fmt: skip
    out += [rect(256, 70, 13, 5, "#8a90a8"), rect(256, 75, 3, 1, "#8a90a8"), rect(266, 75, 3, 1, "#8a90a8"),
            rect(258, 72, 3, 1, "#22263a"), rect(259, 71, 1, 3, "#22263a"), rect(264, 73, 1, 1, "#d9822b"),
            rect(266, 71, 1, 1, "#6fd08c")]  # fmt: skip
    return "".join(out)


def robots():
    """Four agents walk right to left, so the crates read PLAN, BUILD, TEST, SHIP."""
    out, secs = [], 40
    for i, (label, color) in enumerate(CRATES):
        x = 20 + i * 80
        width = len(label) * 4 + 1
        cx = 5 - width // 2
        out.append(
            f'<g class="walk" transform="translate({x},0)" style="animation-delay:-{(290 - x) / 320 * secs:.2f}s">'
            + rect(1, 126, 8, 1, "#000", 'opacity="0.25"')
            + rect(cx, 111, width, 7, "#d9a066")
            + write(label, cx + 1, 112, "#4a2d17")
            + sprite(ROBOT, 0, 118, {"B": color, "D": "#22263a", "E": "#fff6c9"})
            + f'<g class="step-a">{rect(2, 124, 2, 2, "#4a5270")}{rect(6, 124, 2, 2, "#4a5270")}</g>'
            + f'<g class="step-b">{rect(4, 124, 2, 2, "#4a5270")}</g></g>'
        )  # fmt: skip
    return "".join(out)


def room():
    t = COLORS
    screen, typing = monitor(t)
    css = f"""
.twinkle{{animation:twinkle 4s steps(3) infinite alternate}}@keyframes twinkle{{to{{opacity:.15}}}}
.blink{{animation:blink 20s infinite}}@keyframes blink{{0%,60%{{opacity:1}}60.1%,100%{{opacity:0}}}}
.flicker{{animation:flicker 9s infinite}}@keyframes flicker{{0%,91%,93%,95%,100%{{opacity:1}}92%,94%{{opacity:.45}}}}
.cursor{{animation:cur 1s steps(1) infinite}}@keyframes cur{{50%{{opacity:0}}}}
.steam{{animation:steam 4.8s infinite}}@keyframes steam{{0%{{opacity:0;transform:translateY(4px);animation-timing-function:steps(4)}}33.33%{{opacity:.8;transform:translateY(0);animation-timing-function:steps(8)}}100%{{opacity:0;transform:translateY(-8px)}}}}
.zzz{{animation:zzz 4.8s steps(12) infinite}}@keyframes zzz{{from{{opacity:.9;transform:translate(0,0)}}to{{opacity:0;transform:translate(6px,-14px)}}}}
.second{{animation:second 60s steps(60) infinite}}@keyframes second{{to{{transform:rotate(360deg)}}}}
.walk{{animation:walk 40s steps(320) infinite}}@keyframes walk{{from{{transform:translateX(290px)}}to{{transform:translateX(-30px)}}}}
.frame-a,.step-a{{animation:swap 1.6s steps(1) infinite}}.frame-b,.step-b{{animation:swap 1.6s steps(1) -.8s infinite}}
.step-a,.step-b{{animation-duration:.5s}}.step-b{{animation-delay:-.25s}}@keyframes swap{{0%{{opacity:1}}50%{{opacity:0}}}}
{typing}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.frame-b,.step-b,.zzz{{opacity:0}}}}
"""
    stripes = "".join(rect(x, 0, 8, 98, t["stripe"]) for x in range(0, W, 16))
    boards = "".join(rect(0, y, W, 1, t["board"]) for y in (106, 113, 121))
    plant = sprite(PLANT, 18, 92, {"G": "#4f9d69", "R": "#d06a4c", "T": "#b3543a"})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 4}" height="{H * 4}" shape-rendering="crispEdges" role="img" aria-labelledby="title">
<title id="title">Pixel art room: a terminal types, a cat sleeps on the desk, small robots carry crates labelled plan, build, test and ship</title>
<metadata>Author: Felix</metadata>
<style>{css}</style>
<defs><clipPath id="room"><rect width="{W}" height="{H}" rx="4"/></clipPath><clipPath id="pane"><rect x="14" y="14" width="56" height="48"/></clipPath><clipPath id="screen"><rect x="94" y="32" width="92" height="46"/></clipPath>
<filter id="blur" x="-20%" y="-100%" width="140%" height="300%"><feGaussianBlur stdDeviation="2.5"/></filter>
<radialGradient id="halo"><stop offset="0.5" stop-color="{t["halo"]}" stop-opacity="{t["halo_opacity"]}"/><stop offset="1" stop-color="{t["halo"]}" stop-opacity="0"/></radialGradient></defs>
<g clip-path="url(#room)">{rect(0, 0, W, 100, t["wall"])}{stripes}{rect(0, 98, W, 2, t["skirting"])}{rect(0, 100, W, 30, t["floor"])}{boards}
{window(t)}{sign(t)}{shelves(t)}{screen}{desk(t)}{plant}{robots()}</g>
</svg>
"""


if __name__ == "__main__":
    assets = Path(__file__).resolve().parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    path = assets / "room.svg"
    path.write_text(room(), encoding="utf-8")
    print(f"{path.name}: {path.stat().st_size / 1024:.0f} KB")
