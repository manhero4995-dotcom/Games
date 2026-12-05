#!/usr/bin/env python3
"""Insert a Play Lab block (demo film + poster + real-use steps + IQ note)
into each game fragment, just before its .game-foot. Idempotent:
re-running replaces the marked block."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GAMES = {
1: dict(file="_part04-game1.html", slug="game1-pattern", name="Pattern Memory",
    film="the lanterns light up, go out, and are rebuilt tap by tap",
    setup="Robot face (or tablet 5 × 5 grid) in front of the child. Green confirm button reachable. ####",
    steps=[
      "<b>Setup (adult, 1 min).</b> Quiet table, child seated where all 25 squares are visible. Run 2 practice patterns unscored.",
      "<b>Adult says:</b> “Watch the lanterns light up. Then lights out — you build the same picture from memory.”",
      "<b>Child plays.</b> Study 3 s → grid blanks → child taps squares → taps again to undo a mistake → press green confirm. One pattern at a time.",
      "<b>Stop rule.</b> End after 8 scored patterns or ≈10 min. Praise effort (“you held 5 lanterns in your head”), never a label.",
    ],
    score="<b>Pattern span</b> (largest exact pattern) + <b>cell accuracy</b> (hits / misses / false taps per pattern). Write the span and date — progress means <i>this child vs. last month</i>, not vs. a norm table.",
    iq="<b>Skill shared with IQ tests:</b> visual working memory — also sampled by IQ subtests. <b>Not an IQ score:</b> our patterns, timing and scoring are new, so no IQ number, percentile or “brain age” can be read from it."),
2: dict(file="_part05-game2.html", slug="game2-reaction", name="Robot Reflex",
    film="the wait, the flash, the matching button press and the millisecond score",
    setup="Four big buttons in a row, robot face facing the child, dominant hand free.",
    steps=[
      "<b>Setup.</b> Buttons 1–4 in reach. 4 practice trials: first any-button, then match symbol + colour.",
      "<b>Adult says:</b> “Wait for the light… GO — press the matching button as fast as you can.”",
      "<b>Child plays.</b> Random wait 1.2–3 s (so guessing fails) → flash → one press → robot stamps the time. Rest 2 s between trials.",
      "<b>Stop rule.</b> 16 scored trials max. If the child starts slamming buttons, pause and re-teach waiting.",
    ],
    score="<b>Median correct reaction time (ms)</b> + accuracy %. Anticipations (&lt;150 ms) and misses are logged, never averaged in as “fast”.",
    iq="<b>Skill shared with IQ tests:</b> processing speed — IQ tests sample it, but real IQ batteries combine many abilities under normed conditions. <b>This game gives a reaction time, not an IQ.</b>"),
3: dict(file="_part06-game3.html", slug="game3-spatial", name="Spatial Memory",
    film="pads light in sequence, then the child repeats the path in order",
    setup="Nine-pad constellation tray (irregular layout) flat on the table, child on the side with the lowest pad number hidden — layout never changes mid-study.",
    steps=[
      "<b>Setup.</b> Tray fixed in place. 2 practice paths (length 2–3) unscored, adult taps slowly.",
      "<b>Adult says:</b> “Watch the comet. Then tap the same places, in the same order.”",
      "<b>Child plays.</b> Pads light 600 ms on / 200 ms gap → child taps the path back. Wrong order = that trial ends kindly: “Watch again.”",
      "<b>Stop rule.</b> Stop after 3 misses at a length, or ≈10 min. Offer a break — memory games tire fast.",
    ],
    score="<b>Maximum correct sequence span</b> + errors by position. Order errors are data, not carelessness — record which step broke.",
    iq="<b>Skill shared with IQ tests:</b> visuospatial working memory (the Corsi idea). <b>Not a Corsi score and not an IQ:</b> this tray, timing and scoring are new; published Corsi norms must not be applied to it."),
4: dict(file="_part07-game4.html", slug="game4-shape", name="Shape Sorting",
    film="sorting yellow/blue, then the rule switches to star/droplet on the same cards",
    setup="Left/right bin buttons, a small deck of bivalent cards (yellow star, blue droplet, blue star, yellow droplet). Adult swaps button caps at the switch.",
    steps=[
      "<b>Setup.</b> Caps: yellow (left) / blue (right). 4 practice cards unscored — child sorts by colour, adult confirms setup only.",
      "<b>Adult says:</b> “Now the rule changes! Same cards — sort by SHAPE. Star left, droplet right.”",
      "<b>Child plays.</b> One card at a time, press left/right bin. No “wrong!” during scored trials — robot stays neutral.",
      "<b>Stop rule.</b> 16 post-switch trials or ≈8 min. If frustrated, return to colour game as a cool-down success.",
    ],
    score="<b>Post-switch accuracy</b> and <b>switch cost</b> (first 4 trials after the change vs. later). Perseverative errors (old rule answers) are the interesting data.",
    iq="<b>Skill shared with IQ tests:</b> cognitive flexibility / set-shifting, sampled in intelligence batteries. <b>Not an IQ score:</b> no norms exist for this card/button version."),
5: dict(file="_part08-game5.html", slug="game5-maze", name="Maze Planning",
    film="drawing the plan on the tablet, then tracing it with the stylus on the copper maze",
    setup="Copper-tape maze board (overlay A/B/C), grounded stylus, tablet beside the board showing the same maze plan-first. Wall contact gives a soft tick — <b>never a shock</b>.",
    steps=[
      "<b>Setup.</b> Overlay fixed, stylus tethered. One demo maze unscored where the adult traces slowly.",
      "<b>Adult says:</b> “First draw your route on the tablet. Then trace YOUR plan on the board. Walls tick — just keep going.”",
      "<b>Child plays.</b> Study board → finger-draw plan (1 erase) → press “trace” → follow plan with stylus from START to GOAL. Deviations allowed, logged.",
      "<b>Stop rule.</b> One maze ≈3–4 min. Stop the set after 3 mazes or if the child is rubbing the board/edges — check tape integrity.",
    ],
    score="<b>Plan excess length</b> (plan vs. shortest route), <b>wall contacts</b>, and <b>completion</b> — separately for plan and trace. A perfect trace of a wrong plan is still a planning error.",
    iq="<b>Skill shared with IQ tests:</b> planning / executive function, cousin of maze subtests in IQ batteries. <b>Not an IQ score:</b> finger-plan + stylus trace is a new task with no norms."),
6: dict(file="_part09-game6.html", slug="game6-stroop", name="Stroop — Day / Night",
    film="sun means press moon, moon means press sun — the deliberate conflict",
    setup="Robot face centre, sun button left, moon button right (caps fixed). Practice must be boring before scoring starts.",
    steps=[
      "<b>Setup.</b> COPY block first (see sun → press sun), 8 practice trials until the child gets ≥7 right.",
      "<b>Adult says:</b> “Now the trick rule: see a SUN, press MOON. See a MOON, press SUN. One press.”",
      "<b>Child plays.</b> OPPOSITE block, 16 trials, random order. Robot gives <b>no</b> right/wrong sound during scored trials.",
      "<b>Stop rule.</b> ≈5–8 min total. If the child cannot hold the opposite rule after practice, score stays at practice — do not force the test block.",
    ],
    score="<b>Opposite-block accuracy</b> and <b>interference cost</b> (opposite vs. copy accuracy/time). Errors where the child pressed what they <i>saw</i> are the classic interference errors — note them.",
    iq="<b>Skill shared with IQ tests:</b> interference control / executive function, which intelligence batteries sample. <b>Not an IQ score</b> — and no reading is required, unlike classic Stroop."),
7: dict(file="_part10-game7.html", slug="game7-attention", name="Beacon Watch",
    film="a long blue sea, one rare gold diamond, and the discipline of hands-still",
    setup="Robot face showing the “sea”, one green button only. Quiet room — this game needs low distraction by design.",
    steps=[
      "<b>Setup.</b> 1 practice minute unscored. Confirm the child can press within the window when gold appears.",
      "<b>Adult says:</b> “You are the lighthouse keeper. Press GREEN only for the gold diamond. Everything else — hands still.”",
      "<b>Child plays.</b> 48 short windows, 12 with gold. No sound or countdown warns of the target. Adult watches silently, no prompting.",
      "<b>Stop rule.</b> One run ≈4–6 min, then a real break. Fidgeting is data (false alarms), not misbehaviour to punish.",
    ],
    score="<b>Hit rate</b> (gold pressed in time), <b>false alarms</b> (presses on blue/white/amber), and <b>RT variability</b> across the run — fatigue shows as rising wobble.",
    iq="<b>Skill shared with IQ tests:</b> sustained attention supports every IQ subtest, but attention itself is not IQ. <b>This game cannot diagnose ADHD or attention problems</b> — it only describes this session’s watching."),
8: dict(file="_part11-game8.html", slug="game8-reasoning", name="Missing Piece",
    film="reading the 3 × 3 rule, choosing the missing piece, pressing its number",
    setup="Tablet shows an original 3 × 3 matrix (bottom-right empty) + 4 options numbered 1–4 matching the four buttons. No timer visible.",
    steps=[
      "<b>Setup.</b> 2 unscored example items where the adult thinks the rule out loud: “Shape changes down, count changes across…”",
      "<b>Adult says:</b> “Find the rule. Which piece completes the pattern? Press its number.”",
      "<b>Child plays.</b> One item at a time, unlimited thinking time within the session cap. No feedback during a level set.",
      "<b>Stop rule.</b> ≈9 min / one level set. If the child guesses randomly, drop a level — guessing is not reasoning data.",
    ],
    score="<b>Accuracy by level</b> (count → shape+count → transformation) + <b>error type</b> (wrong-shape vs. wrong-count vs. random). The error pattern is the evidence.",
    iq="<b>Skill shared with IQ tests:</b> fluid/matrix reasoning is the closest cousin to IQ-test items — <b>but these are original items with no norms</b>, so the result is a level profile, never an IQ score. A real IQ needs a validated, normed test given by a qualified professional."),
}

TEMPLATE = """<!-- PLAYLAB:{n} -->
  <section class="playlab" aria-label="Play Lab for {name}: film, poster and real-use instructions">
    <div class="playlab-head">
      <span class="pl-badge">▶ PLAY LAB · FILM + POSTER + REAL PLAY</span>
      <h3>Watch it first — then play it for real</h3>
      <p>The short film shows {film}. Watch it together once, say the rule out loud, do the unscored practice, <b>then</b> score the test block.</p>
    </div>
    <div class="pl-grid">
      <figure class="pl-film">
        <div class="pl-screen">
          <video class="pl-video" src="assets/videos/{slug}-demo.webm" poster="assets/posters/{slug}-poster.png" autoplay muted loop playsinline preload="metadata" aria-label="Demo video for {name}: {film}"></video>
          <span class="pl-live">DEMO VIDEO · loops · sound not needed</span>
          <button class="pl-toggle" type="button" aria-pressed="false">❚❚ Pause film</button>
        </div>
        <figcaption>Film steps: {steps_short} ·
          <a href="assets/videos/{slug}-demo.webm" download>⬇ Video (WebM)</a> ·
          <a href="assets/videos/{slug}-demo.mp4" download>⬇ Video (MP4)</a> ·
          <a href="assets/demos/{slug}-demo.gif" download>⬇ Film (GIF)</a> ·
          <a href="assets/posters/{slug}-poster.png" download>⬇ Poster (PNG)</a></figcaption>
      </figure>
      <div class="pl-steps">
        <h4>How to play — real use (≈10 minutes)</h4>
        <p class="pl-setup"><b>On the table:</b> {setup}</p>
        <ol>
{steps_html}
        </ol>
      </div>
    </div>
    <div class="pl-bottom">
      <div class="pl-score"><h4>✎ Write this score down</h4><p>{score}</p></div>
      <div class="pl-iq"><h4>IQ — the honest answer</h4><p>{iq}</p></div>
    </div>
    <details class="pl-poster">
      <summary>🖼 Poster image — tap to enlarge / print for the wall of the room</summary>
      <img src="assets/posters/{slug}-poster.png" alt="Play poster for {name} with the four how-to-play steps" loading="lazy">
      <p>Print tip: A4 landscape, colour. The poster repeats the film’s 4 steps so a new adult can run the game without re-reading the dossier.</p>
    </details>
  </section>
<!-- /PLAYLAB:{n} -->
"""

SHORTS = {
1:"Look → Remember → Rebuild → Score", 2:"Wait → Flash! → Timed on robot → Score",
3:"Watch → Hold order → Repeat → Score", 4:"Sort by colour → Rule changes → Let go → Score",
5:"Study → Draw plan → Trace → Score", 6:"Copy practice → Opposite → No sound → Score",
7:"Watch sea → Gold = press → No warning → Score", 8:"Study rule → Empty cell → Choose 1–4 → Score"}

for n, g in GAMES.items():
    setup = g["setup"].replace(" ####","")  # (marker removed)
    steps_html = "\n".join(f"          <li>{s}</li>" for s in g["steps"])
    block = TEMPLATE.format(n=n, name=g["name"], slug=g["slug"], film=g["film"],
                            steps_short=SHORTS[n], setup=setup, steps_html=steps_html,
                            score=g["score"], iq=g["iq"])
    path = os.path.join(ROOT, g["file"])
    src = open(path, encoding="utf-8").read()
    marker = f"<!-- PLAYLAB:{n} -->"
    if marker in src:
        src = re.sub(rf"<!-- PLAYLAB:{n} -->.*?<!-- /PLAYLAB:{n} -->\n", block, src, flags=re.S)
        action = "updated"
    else:
        assert '  <div class="game-foot">' in src, g["file"]
        src = src.replace('  <div class="game-foot">', block + '  <div class="game-foot">', 1)
        action = "inserted"
    open(path, "w", encoding="utf-8").write(src)
    print(f"game {n} {g['name']}: {action}")
print("done")
