#!/usr/bin/env python3
"""'Real Test Day' storyboard: poster PNG + looping GIF + real WebM/MP4 film
showing how a real child testing session works in a real place.
Illustrated storyboard (not a photo of real children) - labelled as such in the page.
Usage: python3 tools/make_testday.py"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import make_media as m
import make_videos as mv

ROOT = m.ROOT
INK, CREAM, PAPER, MUT = m.INK, m.CREAM, m.PAPER, m.MUT
TEAL, CORAL, SUN, BLUE, GREEN = m.TEAL, m.CORAL, m.SUN, m.BLUE, m.GREEN
SKINS = ["#f2c79b", "#c68642", "#8d5524", "#ffdbac"]

def rr(d, box, r=12, fill=None, outline=None, width=2): m.rr(d, box, r, fill, outline, width)
def T(d, xy, s, size=18, fill=INK, bold=False, serif=False, anchor="la"): m.txt(d, xy, s, size, fill, bold, serif, anchor)

def person(d, x, gy, h=210, shirt=TEAL, pants="#334155", skin=SKINS[0], hair="#333", arm="down", seated=False):
    hr = h * 0.11; hy = gy - h + hr
    if seated:
        # torso above chair seat at gy-40*h/210 approx handled by caller chair; simple: body shorter
        rr(d, [x-h*0.11, hy+hr-4, x+h*0.11, gy-h*0.28], 14, fill=shirt)
        d.rectangle([x-h*0.09, gy-h*0.28, x-6, gy], fill=pants); d.rectangle([x+6, gy-h*0.28, x+h*0.09, gy], fill=pants)
    else:
        rr(d, [x-h*0.11, hy+hr-4, x+h*0.11, gy-h*0.42], 14, fill=shirt)
        d.rectangle([x-h*0.10, gy-h*0.44, x-5, gy], fill=pants); d.rectangle([x+5, gy-h*0.44, x+h*0.10, gy], fill=pants)
    d.ellipse([x-hr, hy-hr, x+hr, hy+hr], fill=skin, outline=hair, width=2)
    d.pieslice([x-hr, hy-hr, x+hr, hy+hr*0.6], 180, 360, fill=hair)
    ay = hy + hr + h*0.06
    if arm == "point":
        d.line([(x+h*0.11, ay), (x+h*0.30, ay-h*0.10)], fill=shirt, width=int(h*0.055))
        d.ellipse([x+h*0.27, ay-h*0.13, x+h*0.34, ay-h*0.06], fill=skin)
    elif arm == "hold":
        d.line([(x+h*0.11, ay), (x+h*0.20, ay+h*0.12)], fill=shirt, width=int(h*0.055))
        d.line([(x-h*0.11, ay), (x-h*0.20, ay+h*0.12)], fill=shirt, width=int(h*0.055))
    elif arm == "press":
        d.line([(x-h*0.11, ay), (x-h*0.24, ay+h*0.16)], fill=shirt, width=int(h*0.055))
        d.line([(x+h*0.11, ay), (x+h*0.26, ay+h*0.10)], fill=shirt, width=int(h*0.055))
    else:
        d.line([(x-h*0.11, ay), (x-h*0.17, ay+h*0.20)], fill=shirt, width=int(h*0.055))
        d.line([(x+h*0.11, ay), (x+h*0.17, ay+h*0.20)], fill=shirt, width=int(h*0.055))

def robot(d, x, y, w=150, lit=True):
    h = w * 0.72
    rr(d, [x, y, x+w, y+h], 18, fill="#f3ead9", outline="#bfb29c")
    fw, fh = w*0.62, h*0.58; fx, fy = x+(w-fw)/2, y+h*0.08
    rr(d, [fx, fy, fx+fw, fy+fh], 12, fill=INK)
    cell = fw/9.5
    for r in range(5):
        for c in range(5):
            on = lit and (r+c) % 3 == 0
            d.ellipse([fx+8+c*cell*1.55, fy+7+r*cell*1.25, fx+8+c*cell*1.55+cell*0.8, fy+7+r*cell*1.25+cell*0.8],
                      fill="#61d4c1" if on else "#243a40")
    for i, col in enumerate([SUN, CORAL, BLUE, GREEN]):
        cx = x + w*(0.22 + i*0.19)
        d.ellipse([cx-11, y+h+8, cx+11, y+h+30], fill=col, outline=INK, width=2)

def table(d, x, y, w):
    d.rectangle([x, y, x+w, y+14], fill="#a9713f")
    d.rectangle([x+12, y+14, x+26, y+78], fill="#8a5a2e"); d.rectangle([x+w-26, y+14, x+w-12, y+78], fill="#8a5a2e")

def room(d, img):
    d.rectangle([0, 0, 960, 540], fill="#f6efe0")
    d.rectangle([0, 400, 960, 540], fill="#e3d3b8")
    rr(d, [40, 44, 300, 210], 8, fill="#cfe4ee", outline="#9db9c4")
    for i in range(3): d.line([(60+i*80, 44), (60+i*80, 210)], fill="#9db9c4", width=4)
    d.rectangle([770, 60, 900, 160], fill="#fffdf8", outline="#c9bda6")
    T(d, (835, 96), "QUIET", 20, fill=CORAL, bold=True, anchor="ma")
    T(d, (835, 126), "testing room", 13, fill=MUT, anchor="ma")

def header(d, n, title):
    rr(d, [24, 18, 936, 66], 12, fill=INK)
    d.ellipse([40, 28, 82, 60], fill=CORAL); T(d, (61, 44), str(n), 20, fill="#fff", bold=True, anchor="mm")
    T(d, (100, 30), title, 22, fill="#fff", bold=True, serif=True)

def caption(d, s):
    rr(d, [24, 470, 936, 522], 12, fill=INK)
    T(d, (44, 496), s, 17, fill="#d9e4df", anchor="lm")

SCENES = []
def scene(n, title, cap):
    def deco(fn):
        def draw(pr):
            img = Image.new("RGB", (960, 540), CREAM); d = ImageDraw.Draw(img)
            room(d, img); header(d, n, title); fn(d, pr); caption(d, cap); return img
        SCENES.append(draw); return draw
    return deco

@scene(1, "Arrive & agree", "Parent + child meet the tester. Consent is signed, questions answered, no surprises.")
def s1(d, pr):
    rr(d, [330, 150, 420, 400], 8, fill="#b08954")  # door
    d.ellipse([398, 272, 412, 286], fill="#f0c978")
    person(d, 520, 430, 230, shirt=BLUE, skin=SKINS[1], hair="#222", arm="hold")
    person(d, 625, 430, 215, shirt=CORAL, skin=SKINS[0], hair="#5a3a1a", arm="down")
    person(d, 715, 430, 150, shirt=SUN, skin=SKINS[2], hair="#111", arm="down")
    rr(d, [455, 300, 545, 370], 6, fill="#fff", outline=INK)
    T(d, (500, 322), "CONSENT", 13, fill=INK, bold=True, anchor="ma")
    d.line([(468, 346), (532, 346)], fill=MUT, width=3); d.line([(468, 360), (518, 360)], fill=MUT, width=3)
    m.txt(d, (500, 385), "✓", 22, fill=TEAL, bold=True, anchor="ma")

@scene(2, "The quiet room is ready", "One child, one adult, no noise, no audience. Everything laid out before the child sits down.")
def s2(d, pr):
    table(d, 300, 320, 360)
    robot(d, 380, 205, 180, lit=int(pr*10) % 2 == 0)
    rr(d, [585, 240, 655, 310], 8, fill=INK); rr(d, [593, 250, 647, 292], 5, fill="#dcebe6")
    T(d, (620, 300), "plan", 11, fill="#fff", anchor="ma")
    rr(d, [330, 330, 372, 400], 6, fill=BLUE); rr(d, [588, 330, 630, 400], 6, fill=GREEN)
    d.ellipse([788, 250, 838, 300], outline=INK, width=4)
    d.line([(813, 275), (813, 258)], fill=INK, width=4); d.line([(813, 275), (826, 282)], fill=INK, width=4)
    rr(d, [245, 115, 525, 165], 10, fill="#fff", outline="#c9bda6")
    T(d, (385, 140), "robot · tablet · buttons ✓ ready", 15, fill=INK, bold=True, anchor="ma")

@scene(3, "Practice together first", "The tester shows the rule, the child tries with help. Practice is never scored.")
def s3(d, pr):
    table(d, 280, 330, 420)
    person(d, 330, 410, 190, shirt=BLUE, skin=SKINS[1], hair="#222", arm="point", seated=True)
    robot(d, 470, 200, 170, lit=pr > 0.15)
    person(d, 760, 420, 150, shirt=SUN, skin=SKINS[2], hair="#111", arm="press", seated=True)
    rr(d, [472, 100, 748, 148], 12, fill="#fff", outline=INK)
    T(d, (610, 124), "“Watch — then you try!”", 16, fill=INK, bold=True, anchor="ma")
    d.polygon([(560, 148), (600, 148), (575, 170)], fill="#fff", outline=INK)
    rr(d, [742, 335, 792, 425], 8, fill="#8a97a3")  # child's chair
    rr(d, [302, 340, 352, 425], 8, fill="#8a97a3")  # tester's chair
    person(d, 330, 410, 190, shirt=BLUE, skin=SKINS[1], hair="#222", arm="point", seated=True)
    person(d, 767, 420, 150, shirt=SUN, skin=SKINS[2], hair="#111", arm="press", seated=True)

@scene(4, "Now the real test", "Child plays by the rules alone. Tester watches silently with a clipboard — no coaching, no hints.")
def s4(d, pr):
    table(d, 280, 330, 420)
    rr(d, [742, 335, 792, 425], 8, fill="#8a97a3")
    person(d, 760, 420, 150, shirt=SUN, skin=SKINS[2], hair="#111", arm="press", seated=True)
    robot(d, 460, 205, 170, lit=pr > 0.45)
    if pr > 0.45: T(d, (545, 185), "GO!", 26, fill=CORAL, bold=True, serif=True, anchor="ma")
    person(d, 255, 430, 220, shirt="#5b7a8a", skin=SKINS[0], hair="#777", arm="hold")
    rr(d, [290, 330, 340, 405], 5, fill="#fff", outline=INK)
    for i in range(4): d.line([(300, 348+i*13), (330, 348+i*13)], fill=MUT, width=3)
    rr(d, [180, 438, 780, 460], 8, fill="#e7ddca")
    if pr > 0.02: rr(d, [180, 438, 180+600*pr, 460], 8, fill=CORAL)
    T(d, (480, 414), "test block running…", 13, fill=MUT, bold=True, anchor="ma")

@scene(5, "Break — always a break", "Short rest, drink, movement. Stopping is allowed. A tired score measures tiredness, not ability.")
def s5(d, pr):
    person(d, 430, 420, 170, shirt=SUN, skin=SKINS[2], hair="#111", arm="hold", seated=True)
    rr(d, [404, 305, 436, 355], 6, fill=CORAL)
    d.line([(426, 305), (430, 282)], fill=INK, width=4)
    person(d, 640, 430, 220, shirt=BLUE, skin=SKINS[1], hair="#222", arm="down")
    d.line([(662, 300), (690, 268)], fill=BLUE, width=10)
    d.ellipse([686, 252, 704, 270], fill=SKINS[1])
    rr(d, [150, 140, 330, 190], 12, fill="#dcebe6", outline=TEAL)
    T(d, (240, 165), "BREAK · 5 min", 20, fill=TEAL, bold=True, anchor="ma")

@scene(6, "Results talk — honestly", "Scores are explained as ‘this child, this game, over time’ — never as a label or an IQ number.")
def s6(d, pr):
    person(d, 250, 430, 220, shirt="#5b7a8a", skin=SKINS[0], hair="#777", arm="point")
    person(d, 430, 430, 210, shirt=CORAL, skin=SKINS[3], hair="#5a3a1a", arm="down")
    person(d, 540, 430, 150, shirt=SUN, skin=SKINS[2], hair="#111", arm="down")
    table(d, 600, 340, 300)
    rr(d, [630, 180, 910, 340], 10, fill="#fff", outline="#c9bda6")
    T(d, (650, 198), "this child · this game · over time", 14, fill=MUT, bold=True)
    d.line([(660, 310), (660, 230)], fill=INK, width=3); d.line([(660, 310), (880, 310)], fill=INK, width=3)
    pts = [(680, 295), (730, 278), (780, 282), (830, 252), (875, 238)]
    n = max(2, int(pr * len(pts)))
    for a, b in zip(pts, pts[1:n]): d.line([a, b], fill=TEAL, width=5)
    for x, y in pts[:n]: d.ellipse([x-7, y-7, x+7, y+7], fill=CORAL)
    rr(d, [760, 358, 900, 418], 8, fill="#fbf1d3", outline=SUN)
    T(d, (830, 378), "NOT an IQ score", 15, fill="#8a5f14", bold=True, anchor="ma")
    T(d, (830, 400), "a progress picture", 12, fill=MUT, anchor="ma")

def poster():
    cw = 760; fh = int(cw*540/960); pitch = fh + 16
    W, H = 1600, 150 + 3*pitch + 44
    img = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 16], fill=CORAL)
    T(d, (48, 40), "REAL TEST DAY", 52, fill=INK, bold=True, serif=True)
    T(d, (50, 104), "How a child is really tested — in a real place, step by step", 23, fill=TEAL, bold=True)
    for i, fn in enumerate(SCENES):
        fr = fn(0.7).resize((cw, fh))
        x, y = 36 + (i % 2) * (cw+16), 150 + (i // 2) * pitch
        img.paste(fr, (x, y))
        d.rounded_rectangle([x, y, x+cw, y+fh], radius=10, outline=CORAL, width=3)
    T(d, (50, H-38), "Smart Educational Robot V1 · storyboard illustration of a real session — practice & play, not diagnosis", 17, fill=MUT, bold=True)
    out = os.path.join(ROOT, "assets", "real", "test-day-storyboard.png")
    img.save(out); print(out, img.size)

def frames(sample_per_scene):
    fns = []
    for fn in SCENES:
        for k in range(sample_per_scene):
            fns.append(lambda fn=fn, k=k: fn(k/max(1, sample_per_scene-1)))
    return fns

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets", "real"), exist_ok=True)
    poster()
    # GIF film (6 samples/scene)
    gifs = [fn(k/5) for fn in SCENES for k in range(6)]
    gout = os.path.join(ROOT, "assets", "real", "test-day-film.gif")
    gifs[0].convert("P", palette=Image.ADAPTIVE, colors=160).save(
        gout, save_all=True,
        append_images=[x.convert("P", palette=Image.ADAPTIVE, colors=160) for x in gifs[1:]],
        duration=260, loop=0, optimize=True)
    print(gout, os.path.getsize(gout)//1024, "KB")
    # Real video (18 frames/scene @12fps = 9 s)
    fd = mv.frames_for(frames(18), loops=1)
    mv.encode("test-day", fd,
              os.path.join(ROOT, "assets", "real", "test-day-film.webm"),
              os.path.join(ROOT, "assets", "real", "test-day-film.mp4"))
