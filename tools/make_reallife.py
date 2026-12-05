#!/usr/bin/env python3
"""Real-life assets: resized copies of licensed real photos + a 'photo film'
(slow zoom over the real photos, captioned) encoded as real WebM/MP4.
Photos are downloaded CC BY works - see assets/real-life/CREDITS.md.
Usage: python3 tools/make_reallife.py   (expects candidates2/*.jpg present)"""
import os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import make_media as m
import make_videos as mv

ROOT = m.ROOT
OUT = os.path.join(ROOT, "assets", "real-life")
CAND = os.path.join(ROOT, "candidates2")

# slug, candidate file, film caption, focal point (fx, fy in 0..1 of the 16:9 crop), credit
PHOTOS = [
 ("blocks-hands", "building-blocks.jpg", "REAL LIFE · Hands sorting colours & shapes — like Shape Shift (Game 04)", (0.45, 0.45),
  "“Child engages in colorful building activity” — Shixart1985, CC BY 2.0, via Wikimedia Commons (curid 191948132)"),
 ("ipad-observation", "ipad-school.jpg", "REAL LIFE · Adult observes silently while the child works — our scored-test rule", (0.55, 0.45),
  "“student_ipad_school” — flickingerbrad, CC BY 2.0, via Flickr (photo 6660047789)"),
 ("robotics-class", "robotics-class.jpg", "REAL LIFE · Children programming a small robot in class — our robot's classroom", (0.5, 0.5),
  "“Courses on Robotics for School Aged Children” — MIPT Photostream, CC BY 2.0, via Flickr"),
 ("tablets-teacher", "tablets-class07.jpg", "REAL LIFE · Teacher at the table with children's tablets — practice first, together", (0.5, 0.45),
  "“Tablet en el Aula 07” — abg_colegio, CC BY 2.0, via Flickr"),
 ("board-cube-game", "squashed-board.jpg", "REAL LIFE · Two children thinking hard over a 3D puzzle game — like Missing Piece (Game 08)", (0.55, 0.5),
  "“Squashed 3D Board Game” — PlaSmart Inc, CC BY 2.0, via Flickr"),
 ("chess-tournament", "chess-tourney.jpg", "REAL LIFE · A hall of quiet focus — sustaining attention, like Beacon Watch (Game 07)", (0.5, 0.4),
  "“kid's chess tournament” — ninahale, CC BY 2.0, via Flickr"),
]

def processed(slug, fname):
    im = Image.open(os.path.join(CAND, fname)).convert("RGB")
    if im.width > 1280:
        im = im.resize((1280, int(1280 * im.height / im.width)), Image.LANCZOS)
    out = os.path.join(OUT, slug + ".jpg")
    im.save(out, quality=82, optimize=True)
    print(out, im.size, os.path.getsize(out)//1024, "KB")
    return im

def crop169(im, fx, fy, zoom):
    W, H = im.size
    cw, ch = W / zoom, W / zoom * 9 / 16
    if ch > H:  # portrait photo: use full height, crop width to 16:9
        ch = H; cw = ch * 16 / 9
    cx = min(max(fx * W, cw/2), W - cw/2); cy = min(max(fy * H, ch/2), H - ch/2)
    return im.crop((int(cx-cw/2), int(cy-ch/2), int(cx+cw/2), int(cy+ch/2))).resize((960, 540), Image.LANCZOS)

def captioned(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 476, 960, 540], fill=m.INK)
    m.txt(d, (28, 508), text, 17, fill="#ffffff", bold=True, anchor="lm")
    m.txt(d, (932, 508), "REAL PHOTO", 12, fill="#f0c978", bold=True, anchor="rm")
    return im

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    imgs = [(slug, processed(slug, f), cap, fx_fy) for slug, f, cap, fx_fy, _c in PHOTOS]
    # photo film frames: 36 per photo (3 s @ 12 fps), zoom 1.00 -> 1.14
    fd = os.path.join("/tmp/opencode", "rlframes"); shutil.rmtree(fd, ignore_errors=True); os.makedirs(fd)
    idx = 0; poster_saved = False
    for slug, im, cap, (fx, fy) in imgs:
        for k in range(36):
            z = 1.0 + 0.14 * (k / 35)
            fr = captioned(crop169(im, fx, fy, z), cap)
            fr.save(os.path.join(fd, f"{idx:04d}.png")); idx += 1
            if slug == "ipad-observation" and k == 18:
                fr.save(os.path.join(OUT, "photo-film-poster.jpg"), quality=84, optimize=True); poster_saved = True
    print("poster:", poster_saved)
    mv.encode("real-life-photos", fd,
              os.path.join(OUT, "real-life-photo-film.webm"),
              os.path.join(OUT, "real-life-photo-film.mp4"))
    # credits file
    lines = ["# Real-life photos — credits & licences", "",
             "All photos are real photographs by their credited authors, shared under Creative Commons",
             "Attribution (CC BY 2.0) licences via Wikimedia Commons / Flickr / Openverse.",
             "The photo film is made from these same photos (slow zoom + captions) — it is not film",
             "of a test session, and none of the children pictured are taking an IQ test here.", ""]
    for slug, _f, _cap, _fx, credit in PHOTOS:
        lines.append(f"- `{slug}.jpg` — {credit}")
    lines += ["",
              "Earlier Real Test Day photos (assets/real/):",
              "- `classroom-tablets-photo.jpg` — “Tablet en el Aula 06”, abg_colegio, CC BY 2.0, via Flickr/Openverse",
              "- `binet-simon-iq-test-plate.jpg` — J. E. Wallace Wallin, CC BY 4.0, via Wikimedia Commons"]
    open(os.path.join(OUT, "CREDITS.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("credits written")
