#!/usr/bin/env python3
"""Encode REAL video files (WebM + MP4) for the 8 game demo films.
Renders the same frames as the GIFs (tools/make_media.py) to PNGs, then
encodes with GStreamer (gst-launch-1.0: vp8enc/webmmux and x264enc/mp4mux).
Usage: python3 tools/make_videos.py [game-number ...]"""
import os, subprocess, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_media as m

ROOT = m.ROOT
TMP = "/tmp/opencode/vidframes"
FR = 12

def encode(slug, frames_dir, out_webm, out_mp4):
    pat = os.path.join(frames_dir, "%04d.png")
    caps = 'caps="image/png,framerate=(fraction)12/1,width=(int)960,height=(int)540"'
    pipe_w = ["gst-launch-1.0", "-q", "multifilesrc", f"location={pat}", "index=0", caps, "!",
              "pngdec", "!", "videoconvert", "!", "vp8enc", "deadline=1", "target-bitrate=900000", "!",
              "webmmux", "!", "filesink", f"location={out_webm}"]
    subprocess.run(pipe_w, check=True, capture_output=True)
    pipe_m = ["gst-launch-1.0", "-q", "multifilesrc", f"location={pat}", "index=0", caps, "!",
              "pngdec", "!", "videoconvert", "!", "video/x-raw,format=(string)I420", "!",
              "x264enc", "tune=zerolatency", "bitrate=900", "key-int-max=24", "!", "mp4mux", "!",
              "filesink", f"location={out_mp4}"]
    subprocess.run(pipe_m, check=True, capture_output=True)
    print(out_webm.split("/")[-1], os.path.getsize(out_webm)//1024, "KB |",
          out_mp4.split("/")[-1], os.path.getsize(out_mp4)//1024, "KB")

def frames_for(draw_fn, loops=2):
    d = os.path.join(TMP, "cur")
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    idx = 0
    for _ in range(loops):
        for fn in draw_fn:
            fn().save(os.path.join(d, f"{idx:04d}.png")); idx += 1
    return d

if __name__ == "__main__":
    sel = [int(a) for a in sys.argv[1:]] or list(range(1, 9))
    os.makedirs(os.path.join(ROOT, "assets", "videos"), exist_ok=True)
    for g in m.GAMES:
        if g["n"] not in sel: continue
        fns = [(lambda ph=ph, f=f, g=g: m.render_frame(g, ph, f/6))
               for ph in range(4) for f in range(6)]
        fd = frames_for(fns, loops=2)
        encode(g["slug"], fd,
               os.path.join(ROOT, "assets", "videos", g["slug"] + "-demo.webm"),
               os.path.join(ROOT, "assets", "videos", g["slug"] + "-demo.mp4"))
