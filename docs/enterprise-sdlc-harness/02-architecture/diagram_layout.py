"""Render local architecture figure inputs as 300 dpi PNGs."""

from collections import Counter
from math import atan2, cos, sin
from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont

W = 1800
INK = "#132D44"
MUTED = "#40576D"
LINE = "#3A6888"
PALETTE = {
    "control": ("#E0EDF6", "#246187"),
    "tool": ("#E1F2EC", "#28715D"),
    "human": ("#FFF0D5", "#8C631F"),
    "data": ("#EBEDF8", "#535F9B"),
    "external": ("#F8E8E7", "#9A5551"),
}
FONT_DIR = Path("C:/Windows/Fonts")


def font(size, bold=False):
    name = "segoeuib.ttf" if bold else "segoeui.ttf"
    return ImageFont.truetype(str(FONT_DIR / name), size)


def arrow(draw, start, end, color=LINE, width=5):
    draw.line([start, end], fill=color, width=width)
    angle = atan2(end[1] - start[1], end[0] - start[0])
    head = [end] + [
        (end[0] - 19 * cos(angle + offset), end[1] - 19 * sin(angle + offset))
        for offset in (-0.48, 0.48)
    ]
    draw.polygon(head, fill=color)


def label(draw, x, y, title, size=27, bold=False, anchor="mm", color=INK):
    draw.text((x, y), title, anchor=anchor, fill=color, font=font(size, bold))


def edge_label(draw, x, y, title, size=24):
    bounds = draw.textbbox((x, y), title, anchor="mm", font=font(size, True))
    draw.rounded_rectangle((bounds[0]-8, bounds[1]-4, bounds[2]+8, bounds[3]+4), 7, fill="white")
    label(draw, x, y, title, size, True, color=MUTED)


def frame(figure, height):
    image = Image.new("RGB", (W, height), "white")
    d = ImageDraw.Draw(image)
    d.rounded_rectangle((7, 7, W-8, height-8), 25, outline="#C7D7E4", width=5)
    label(d, 55, 53, figure["title"], 38, True, "lm")
    d.line([(55, 93), (W-55, 93)], fill="#AED0E5", width=3)
    return image, d


def draw_note(d, figure, top):
    for idx, line in enumerate(wrap(figure["note"], width=116)):
        label(d, 55, top + 31*idx, line, 25, False, "lm", MUTED)


def network(figure):
    nodes = figure["nodes"]
    depth = max(n["y"] for n in nodes)
    image, draw = frame(figure, 235 + 215 * (depth+1))
    centres = {n["id"]: (315+n["x"]*585, 204+n["y"]*215) for n in nodes}
    seen = Counter(tuple(sorted(edge[:2])) for edge in figure["edges"])
    for a, b, name, *route in figure["edges"]:
        ax, ay = centres[a]
        bx, by = centres[b]
        horizontal = ay == by
        if horizontal and abs(ax-bx) > 700:
            top = ay - 90
            origin, target = (ax, ay-62), (bx, by-62)
            points = [origin, (ax, top), (bx, top), target]
            draw.line(points[:-1], fill=LINE, width=5)
            arrow(draw, points[-2], target)
            edge_label(draw, (ax+bx)/2, top, name)
            continue
        duplicate = seen[tuple(sorted((a, b)))] > 1
        if horizontal:
            sign = 1 if bx > ax else -1
            offset = sign*23 if duplicate else 0
            origin = (ax+214*sign, ay+offset)
            target = (bx-214*sign, by+offset)
        else:
            sign = 1 if by > ay else -1
            ax_shift = sign*32 if duplicate else 0
            origin = (ax+ax_shift, ay+62*sign)
            target = (bx+ax_shift, by-62*sign)
        arrow(draw, origin, target)
        xmid, ymid = ((origin[0]+target[0])/2, (origin[1]+target[1])/2)
        if horizontal:
            available = abs(target[0]-origin[0])-20
            size = 23
            while size > 15 and draw.textlength(name,font=font(size,True)) > available:
                size -= 1
            edge_label(draw, xmid, ymid-19 if not duplicate else ymid-15, name, size)
        else:
            edge_label(draw, xmid, ymid, name, 23)
    for node in nodes:
        x, y = centres[node["id"]]
        fill, border = PALETTE[node["kind"]]
        draw.rounded_rectangle((x-214, y-62, x+214, y+62), 16, fill=fill, outline=border, width=4)
        lines = node["label"].splitlines()
        for idx, line in enumerate(lines):
            size = 25
            while size > 17 and draw.textlength(line,font=font(size,idx == 0)) > 400:
                size -= 1
            label(draw, x, y+31*(idx-(len(lines)-1)/2), line, size, idx == 0)
    draw_note(draw, figure, image.height-81)
    return image


def sequence(figure):
    lanes = figure["lanes"]
    steps = figure["steps"]
    image, draw = frame(figure, 290 + 70*len(steps))
    xs = [210+i*(1380/(len(lanes)-1)) for i in range(len(lanes))]
    for x, name in zip(xs, lanes):
        draw.rounded_rectangle((x-174, 117, x+174, 177), 11, fill="#E0EDF6", outline="#246187", width=3)
        label(draw, x, 147, name, 25, True)
        for y in range(178, image.height-102, 16):
            draw.line([(x,y), (x,y+8)], fill="#91A5B6", width=3)
    for index, (a, b, title) in enumerate(steps, 1):
        y = 182+70*index
        start, end = xs[a], xs[b]
        label(draw, 39, y-16, f"{index:02d}", 22, True, "lm", MUTED)
        if a == b:
            draw.line([(start,y-6), (start+99,y-6), (start+99,y+10)], fill=LINE, width=4)
            arrow(draw, (start+99,y+10), (start,y+10))
        else:
            arrow(draw, (start,y), (end,y))
        x = (start+end)/2 if start != end else start+143
        if a == b and start >= W/2:
            x = start-122
        x = max(290,min(W-292,x))
        edge_label(draw, x, y-24, title, 23)
    draw_note(draw, figure, image.height-74)
    return image


def transition_panel(figure, transitions):
    height = 840
    image, draw = frame(figure, height)
    labels = {
        "NOT_STARTED": "Not started", "IN_PROGRESS": "In progress",
        "WAITING_FOR_APPROVAL": "Waiting for approval", "PASSED": "Passed",
        "FAILED": "Failed", "BLOCKED": "Blocked", "COMPLETED": "Completed",
        "SKIPPED": "Skipped",
    }
    for index, (source, target) in enumerate(transitions):
        column, row = divmod(index, 8)
        x, y = 61+column*875, 144+row*73
        for dx, state in [(0, source), (454, target)]:
            draw.rounded_rectangle((x+dx,y-23,x+dx+342,y+23), 10, fill="#E0EDF6", outline="#246187", width=3)
            label(draw, x+dx+171, y, labels[state], 26, True)
        arrow(draw, (x+347,y), (x+449,y))
    draw_note(draw, {"note": "All 16 allowed edges from the canonical phase status table. Gates, prerequisite checks and invalidation conditions still apply."}, 764)
    return image


def workflow_panel(figure, phases):
    image, draw = frame(figure, 1290)
    centres = []
    for i, phase in enumerate(phases):
        r, c = divmod(i, 3)
        c = c if r % 2 == 0 else 2-c
        centres.append((315+c*585, 170+r*164))
    for (ax,ay),(bx,by) in zip(centres,centres[1:]):
        if ay == by:
            d = 1 if bx > ax else -1
            arrow(draw,(ax+216*d,ay),(bx-216*d,by))
        else:
            arrow(draw,(ax,ay+53),(bx,by-53))
    for (x,y), phase in zip(centres,phases):
        number, title = phase.split(" ",1)
        fill, border = PALETTE["human" if number=="P08" else "control"]
        draw.rounded_rectangle((x-216,y-53,x+216,y+53),14,fill=fill,outline=border,width=4)
        label(draw,x,y-15,number,30,True)
        label(draw,x,y+20,title,26)
    label(draw, 55, 1080, "Conditional edges", 29, True, "lm")
    notes = [
        "P08 waits for missing approval. P12 failure opens P13 and an approved repair returns to P12.",
        "First-pass P12 success accounts for P13 as skipped. Continue to P14 when both exits qualify.",
        "Review, acceptance or scope changes reopen affected dependencies and invalidate stale evidence.",
    ]
    for i,note in enumerate(notes):
        label(draw,55,1122+i*38,note,25,False,"lm",MUTED)
    return image


def render(figures, output, transitions, phases):
    output.mkdir(exist_ok=True)
    files = {}
    for key, fig in figures.items():
        if key == "states":
            image = transition_panel(fig, transitions)
        elif key == "workflow":
            image = workflow_panel(fig, phases)
        elif "lanes" in fig:
            image = sequence(fig)
        else:
            image = network(fig)
        path = output / f"{key}.png"
        image.save(path, dpi=(300, 300), optimize=True)
        files[key] = path
    return files

