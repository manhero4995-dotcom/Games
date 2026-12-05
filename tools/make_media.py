#!/usr/bin/env python3
"""Generate poster PNGs + looping demo GIFs ("films") for the 8 SER V1 games.
Pure PIL — no ffmpeg needed. GIFs play offline in every browser.
Usage: python3 tools/make_media.py [game-number ...]   (default: all)
"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FDIR = "/usr/share/fonts/truetype/dejavu"
def F(size, bold=False, serif=False):
    n = "DejaVuSerif-Bold.ttf" if serif else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(os.path.join(FDIR, n), max(8, int(size)))
INK="#142a30"; CREAM="#f7f2e7"; PAPER="#fffdf8"; MUT="#687874"
TEAL="#0c6b63"; CORAL="#d85f47"; SUN="#dfa43a"; BLUE="#3f6f9d"; VIOLET="#75568a"; GREEN="#527a54"

def rr(d,box,r=14,fill=None,outline=None,width=2):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def txt(d,xy,s,size=20,fill=INK,bold=False,serif=False,anchor="la"):
    d.text(xy,s,font=F(size,bold,serif),fill=fill,anchor=anchor)
def star(d,cx,cy,r,fill):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rad=r if i%2==0 else r*0.45
        pts.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    d.polygon(pts,fill=fill)
def drop(d,x,y,w,h,fill):
    d.ellipse([x,y+h*0.35,x+w,y+h],fill=fill)
    d.polygon([(x+w*0.2,y+h*0.45),(x+w*0.5,y),(x+w*0.8,y+h*0.45)],fill=fill)
def diamond(d,cx,cy,r,fill,outline=None):
    d.polygon([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],fill=fill,outline=outline)
def caption(img,step,title,sub,accent):
    d=ImageDraw.Draw(img); W,H=img.size; u=W/960
    rr(d,[24*u,448*u,936*u,524*u],14,fill=INK)
    d.ellipse([44*u,464*u,86*u,506*u],fill=accent)
    txt(d,(65*u,485*u),str(step),21,fill="#ffffff",bold=True,anchor="mm")
    txt(d,(104*u,462*u),title,23,fill="#ffffff",bold=True,anchor="la")
    txt(d,(104*u,492*u),sub,15,fill="#b9cdc7",anchor="la")
    txt(d,(916*u,485*u),"SER V1",13,fill="#7fa69d",bold=True,anchor="rm")

# ---------- Game scenes: draw(d, img, phase, prog) on 960x540 stage (caption added later) ----------
def grid5(d,x,y,cell,gap,lit,litfill,dimfill="#243a40",dark=True):
    for r in range(5):
        for c in range(5):
            bx,by=x+c*(cell+gap),y+r*(cell+gap)
            on=(r,c) in lit
            rr(d,[bx,by,bx+cell,by+cell],8,fill=litfill if on else dimfill)

def scene1(d,img,p,pr):
    pat={(0,1),(1,0),(1,2),(2,3),(3,1)}
    txt(d,(70,34),"PATTERN LANTERNS",15,fill=TEAL,bold=True)
    # study grid
    rr(d,[70,64,390,384],16,fill="#dcebe6",outline="#9fc4ba")
    if p==0: grid5(d,105,92,44,6,pat,TEAL,dimfill="#ffffff",dark=False)
    else: grid5(d,105,92,44,6,set(),TEAL,dimfill="#ffffff",dark=False)
    txt(d,(230,352),"STUDY · 3 SEC" if p==0 else "… lights out …",13,fill=MUT,bold=True,anchor="ma")
    # arrow
    d.line([(420,224),(480,224)],fill=SUN,width=6)
    d.polygon([(480,212),(500,224),(480,236)],fill=SUN)
    # rebuild grid
    rr(d,[530,64,850,384],16,fill="#f3ead9",outline="#cbbfa3")
    taps=[(0,1),(1,0),(1,2),(2,3),(3,1)]
    shown=taps[:int(pr*5)] if p>=2 else []
    grid5(d,565,92,44,6,set(shown),TEAL,dimfill="#ffffff",dark=False)
    txt(d,(690,352),"REBUILD FROM MEMORY",13,fill=MUT,bold=True,anchor="ma")
    if p==3:
        rr(d,[430,404,530,440],10,fill=TEAL)
        txt(d,(480,422),"5 / 5  ✓",18,fill="#fff",bold=True,anchor="mm")

def face_panel(d,x,y,w,h,lit,litfill):
    rr(d,[x,y,x+w,y+h],20,fill=INK)
    cell=(w-70)/5; gap=(w-70-cell*5)/4
    grid5(d,x+35,y+35,cell,gap,lit,litfill,dimfill="#243a40")

def scene2(d,img,p,pr):
    txt(d,(70,34),"ROBOT REFLEX",15,fill=CORAL,bold=True)
    lit={(r,c) for r in range(5) for c in range(5)} if p>=1 else set()
    face_panel(d,90,70,300,300,lit,CORAL if p>=1 else "#2a4147")
    if p==1:
        txt(d,(240,220),"GO!",54,fill="#ffffff",bold=True,serif=True,anchor="mm")
        rr(d,[120,392,360,424],10,fill="#f6e3da"); txt(d,(240,408),"random wait 1.2–3 s … then FLASH",14,fill=CORAL,bold=True,anchor="mm")
    else:
        rr(d,[120,392,360,424],10,fill="#f6e3da")
        txt(d,(240,408),"wait for the light … hands still",14,fill=MUT,bold=True,anchor="mm")
    # buttons
    cols=[SUN,CORAL,BLUE,GREEN]; syms=["●","▲","■","★"]
    for i in range(4):
        bx=470+i*105; pressed=(p>=2 and i==1)
        rr(d,[bx,120,bx+84,204],18,fill=cols[i],outline=INK if pressed else None,width=5 if pressed else 1)
        txt(d,(bx+42,162),syms[i],30,fill="#fff",bold=True,anchor="mm")
        txt(d,(bx+42,222),str(i+1),14,fill=MUT,bold=True,anchor="ma")
    if p>=2:
        rr(d,[470,250,890,340],14,fill=PAPER,outline="#c9d4cf")
        txt(d,(495,272),"YOU PRESSED  2",17,fill=MUT,bold=True)
        txt(d,(495,300),"342 ms — correct",30,fill=INK,bold=True,serif=True)
    else:
        rr(d,[470,250,890,340],14,fill=PAPER,outline="#c9d4cf")
        txt(d,(495,272),"MEASURE",17,fill=MUT,bold=True)
        txt(d,(495,300),"median correct time",26,fill=INK,serif=True)

PADS=[(130,120),(250,95),(380,140),(520,110),(180,250),(330,270),(470,250),(240,370),(430,380)]
PATH=[0,2,5,7,8]
def scene3(d,img,p,pr):
    txt(d,(70,34),"COMET TRAIL · WATCH, THEN REPEAT",15,fill=BLUE,bold=True)
    rr(d,[60,64,640,420],18,fill="#dbe7f2",outline="#9db9d4")
    if p>=1:
        n=max(1,int(pr*len(PATH))) if p==1 else len(PATH)
        pts=[PADS[i] for i in PATH[:n]]
        for a,b in zip(pts,pts[1:]): d.line([a,b],fill=SUN,width=7)
    for idx,(x,y) in enumerate(PADS):
        active = p>=1 and idx in PATH[: (int(pr*len(PATH)) if p==1 else len(PATH))]
        done = p>=2 and idx in PATH
        d.ellipse([x-30,y-30,x+30,y+30],fill="#fff" if not active else SUN,outline=BLUE,width=3)
        d.ellipse([x-11,y-11,x+11,y+11],fill=BLUE)
        if active:
            order=PATH.index(idx)+1
            txt(d,(x,y-44),str(order),17,fill=CORAL,bold=True,anchor="ma")
    if p>=2:
        x,y=PADS[PATH[min(4,int(pr*5))]]
        d.ellipse([x-44,y-44,x+44,y+44],outline=CORAL,width=5)
        txt(d,(350,402),"now you tap: 1 → 2 → 3 → 4 → 5",16,fill=INK,bold=True,anchor="ma")
    rr(d,[675,90,900,420],16,fill=PAPER,outline="#c9d4cf")
    txt(d,(700,118),"TIMING",14,fill=MUT,bold=True)
    txt(d,(700,150),"600 ms",34,fill=INK,serif=True); txt(d,(700,190),"pad on",14,fill=MUT)
    txt(d,(700,250),"200 ms",34,fill=INK,serif=True); txt(d,(700,290),"gap · fixed",14,fill=MUT)

def scene4(d,img,p,pr):
    txt(d,(70,34),"SHAPE SHIFT · COLOUR GAME → SHAPE GAME",15,fill="#a5711f",bold=True)
    cards=[("star",SUN),("drop",BLUE),("both",None)]
    for i,(kind,col) in enumerate(cards):
        x=90+i*165
        rr(d,[x,80,x+135,215],14,fill=PAPER,outline="#c9d4cf",width=2)
        cx,cy=x+67,147
        if kind=="star": star(d,cx,cy,38,SUN)
        elif kind=="drop": drop(d,cx-26,cy-36,52,72,BLUE)
        else:
            star(d,cx,cy,38,"#e8d9ae"); drop(d,cx-13,cy-28,26,34,BLUE)
    if p<=1:
        rr(d,[90,260,430,410],16,fill="#fbf1d3",outline=SUN)
        txt(d,(115,285),"PHASE 1 · SORT BY COLOUR",16,fill="#8a5f14",bold=True)
        d.ellipse([140,330,200,390],fill=SUN); txt(d,(170,360),"YELLOW",13,fill="#fff",bold=True,anchor="mm")
        d.ellipse([300,330,360,390],fill=BLUE); txt(d,(330,360),"BLUE",13,fill="#fff",bold=True,anchor="mm")
    else:
        rr(d,[90,260,430,438],16,fill="#dbe7f2",outline=BLUE)
        txt(d,(115,285),"PHASE 2 · SORT BY SHAPE",16,fill=BLUE,bold=True)
        d.ellipse([132,318,212,398],fill="#ffffff",outline=BLUE,width=2); star(d,172,358,30,SUN)
        d.ellipse([292,318,372,398],fill="#ffffff",outline=BLUE,width=2); drop(d,318,326,28,44,BLUE)
        rr(d,[120,404,400,430],8,fill=CORAL); txt(d,(260,417),"RULE CHANGED — same cards!",14,fill="#fff",bold=True,anchor="mm")
    rr(d,[480,260,890,410],16,fill=PAPER,outline="#c9d4cf")
    txt(d,(505,285),"THE INTERESTING MOMENT",15,fill=MUT,bold=True)
    txt(d,(505,325),"A card you sorted right before",20,fill=INK)
    txt(d,(505,355),"is now “wrong” — on purpose.",20,fill=INK)
    txt(d,(505,385),"That switch cost is the score.",17,fill=CORAL,bold=True)

# Cell maze: origin (150,100), cell 82. Route only crosses wall gaps.
WALLS=[((150,100),(478,100)),((150,346),(478,346)),((150,100),(150,346)),((478,100),(478,346)),
       ((232,100),(232,182)),((232,264),(232,346)),
       ((314,100),(314,264)),
       ((396,182),(396,346)),
       ((150,182),(314,182)),((396,182),(478,182)),
       ((396,264),(478,264))]
ROUTE=[(191,305),(191,223),(273,223),(273,305),(355,305),(355,223),(355,141),(437,141)]
def scene5(d,img,p,pr):
    txt(d,(70,34),"QUIET MAZE · PLAN ON TABLET → TRACE ON BOARD",15,fill=GREEN,bold=True)
    rr(d,[70,64,560,420],16,fill="#fbf8f1",outline="#c9bda6")
    for a,b in WALLS: d.line([a,b],fill="#b05c38",width=8)
    n=max(2,int(pr*len(ROUTE))) if p>=1 else 0
    pts=ROUTE[:n]
    for a,b in zip(pts,pts[1:]):
        x1,y1=a; x2,y2=b; seg=14
        steps=max(2,int(math.hypot(x2-x1,y2-y1)//seg))
        for i in range(steps):
            if i%2==0:
                xa=x1+(x2-x1)*i/steps; ya=y1+(y2-y1)*i/steps; xb=x1+(x2-x1)*(i+1)/steps; yb=y1+(y2-y1)*(i+1)/steps
                d.line([(xa,ya),(xb,yb)],fill=TEAL,width=5)
    d.ellipse([176,290,206,320],fill=TEAL); txt(d,(191,326),"START",11,fill=TEAL,bold=True,anchor="ma")
    d.ellipse([422,126,452,156],fill=CORAL); txt(d,(437,164),"GOAL",11,fill=CORAL,bold=True,anchor="ma")
    if p>=1:
        x,y=pts[-1]
        d.line([(x,y),(x+34,y-38)],fill=INK,width=9); d.polygon([(x+27,y-48),(x+40,y-40),(x+30,y-30)],fill=SUN)
    if p==3:
        d.ellipse([218,127,246,155],outline=CORAL,width=4)
        txt(d,(273,196),"tick! wall contact",14,fill=CORAL,bold=True,anchor="ma")
    rr(d,[600,64,900,420],16,fill="#e4efe6",outline=GREEN)
    txt(d,(625,90),"TABLET PLAN FIRST",15,fill=GREEN,bold=True)
    for a,b in [((640,300),(640,230)),((640,230),(720,230)),((720,230),(720,190)),((720,190),(850,190))]:
        d.line([a,b],fill=TEAL,width=4)
    txt(d,(625,330),"finger route stored",16,fill=INK)
    txt(d,(625,360),"1 erase allowed · then trace",15,fill=MUT)

SUNPAT={(0,2),(1,1),(1,2),(1,3),(2,0),(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,2)}
MOONPAT={(0,2),(0,3),(1,1),(1,2),(2,0),(2,1),(3,1),(3,2),(4,2),(4,3)}
def scene6(d,img,p,pr):
    txt(d,(70,34),"DAY / NIGHT · SEE ONE, PRESS THE OTHER",15,fill=VIOLET,bold=True)
    is_sun = p<=1
    face_panel(d,80,70,280,280,SUNPAT if is_sun else MOONPAT,SUN if is_sun else "#cfe0ef")
    txt(d,(220,372),"SUN on the face" if is_sun else "MOON on the face",16,fill=VIOLET,bold=True,anchor="ma")
    txt(d,(220,398),"Press the moon." if is_sun else "Press the sun.",22,fill=INK,serif=True,anchor="ma")
    # two buttons
    for i,(lab,col) in enumerate([("LEFT · SUN",SUN),("RIGHT · MOON",BLUE)]):
        x=480+i*200; pressed=(p==1 and i==1) or (p==3 and i==0)
        d.ellipse([x,120,x+130,250],fill=col,outline=INK if pressed else None,width=6 if pressed else 1)
        if i==0: d.ellipse([x+42,162,x+88,208],fill="#fffdf8")
        else:
            d.ellipse([x+35,155,x+95,215],fill="#fffdf8"); d.ellipse([x+55,155,x+105,215],fill=col)
        txt(d,(x+65,275),lab,15,fill=MUT,bold=True,anchor="ma")
    if p>=1:
        rr(d,[430,320,930,410],12,fill="#f0e9f4",outline=VIOLET)
        msgs={1:("Correct — moon pressed. No sound.","OPPOSITE block ×16 = the measurement"),
              2:("Moon face now: press SUN.","Still no buzzer, no cheer — keep going"),
              3:("Correct — sun pressed. No sound.","COPY ×8 is the control · OPPOSITE ×16 counts")}
        msg,sub=msgs[p]
        txt(d,(455,348),msg,18,fill=INK,bold=True)
        txt(d,(455,380),sub,16,fill=MUT)
    else:
        rr(d,[430,320,930,410],12,fill="#f0e9f4",outline=VIOLET)
        txt(d,(455,355),"Practice first: press what you SEE.",19,fill=INK,bold=True)
        txt(d,(455,385),"COPY ×8 until the rule is boring.",16,fill=MUT)

def scene7(d,img,p,pr):
    txt(d,(70,34),"BEACON WATCH · PRESS ONLY FOR GOLD",15,fill="#2f7e82",bold=True)
    rr(d,[80,64,460,384],18,fill=INK)
    for r in range(5):
        for c in range(5):
            cx,cy=125+c*62,105+r*56
            if (r,c)==(2,2) and p==2:
                diamond(d,cx,cy,25,SUN)
            else:
                d.ellipse([cx-9,cy-9,cx+9,cy+9],fill="#3f6f9d")
    lbl="gold diamond = PRESS" if p==2 else ("pressed! hands still again" if p==3 else "blue sea = hands still")
    txt(d,(270,362),lbl,14,fill=SUN if p==2 else ("#b9cdc7" if p==3 else MUT),bold=True,anchor="ma")
    d.ellipse([600,110,710,220],fill=GREEN,outline=INK if p>=2 else None,width=6 if p>=2 else 1)
    txt(d,(655,165),"●",34,fill="#fff",anchor="mm")
    txt(d,(655,240),"GREEN BUTTON",15,fill=MUT,bold=True,anchor="ma")
    rr(d,[600,280,900,430],14,fill=PAPER,outline="#c9d4cf")
    txt(d,(625,305),"SIGNAL RULES",15,fill=MUT,bold=True)
    txt(d,(625,340),"gold diamond  →  PRESS",19,fill=INK,bold=True)
    txt(d,(625,372),"blue / white / amber  →  wait",17,fill=MUT)
    # one-minute strip
    seq=[0,0,1,0,2,0,0,1,0,0,0,1]
    for i,s in enumerate(seq):
        x=625+i*21; col=SUN if s==1 else ("#fff" if s==2 else "#7fc4c9")
        rr(d,[x,390,x+14,406],3,fill=col,outline="#9db9b2")
    txt(d,(625,410),"48 windows · 12 gold · no target sound",12,fill=MUT)

def scene8(d,img,p,pr):
    txt(d,(70,34),"MISSING PIECE · FIND THE RULE",15,fill="#a44f3f",bold=True)
    rr(d,[60,64,520,420],16,fill="#f6e7df",outline="#d8b3a6")
    shapes=[("c",1),("c",2),("c",3),("s",1),("s",2),("s",3),("t",1),("t",2),("?",0)]
    for i,(kind,n) in enumerate(shapes):
        r,c=divmod(i,3); x=85+c*145; y=85+r*105
        rr(d,[x,y,x+125,y+88],12,fill=PAPER,outline="#a44f3f" if kind=="?" else "#cbbfa3",width=3 if kind=="?" else 1)
        cx,cy=x+62,y+44
        if kind=="?":
            txt(d,(cx,cy),"?",40,fill="#a44f3f",bold=True,anchor="mm")
            if p==1: rr(d,[x+6,y+6,x+119,y+82],10,outline=CORAL,width=4)
        else:
            col=TEAL if kind=="c" else (CORAL if kind=="s" else SUN)
            for k in range(n):
                ox=cx+(k-(n-1)/2)*34
                if kind=="c": d.ellipse([ox-13,cy-13,ox+13,cy+13],fill=col)
                elif kind=="s": rr(d,[ox-13,cy-13,ox+13,cy+13],4,fill=col)
                else: d.polygon([(ox,cy-15),(ox+16,cy+13),(ox-16,cy+13)],fill=col)
    txt(d,(290,402),"shape changes ↓ row · count changes → column",13,fill=MUT,anchor="ma")
    txt(d,(560,80),"CHOOSE ONE",14,fill=MUT,bold=True)
    opts=[("t",2),("s",5),("t",3),("c",1)]
    for i,(kind,n) in enumerate(opts):
        r,c=divmod(i,2); x=560+c*165; y=105+r*110
        rr(d,[x,y,x+145,y+95],12,fill=PAPER,outline="#a44f3f" if (p>=2 and i==2) else "#cbbfa3",width=5 if (p>=2 and i==2) else 1)
        txt(d,(x+14,y+8),str(i+1),14,fill=MUT,bold=True)
        cx,cy=x+72,y+52; col=TEAL if kind=="c" else (CORAL if kind=="s" else SUN)
        for k in range(n):
            ox=cx+(k-(n-1)/2)*26; oy=cy+((k%2)*14-7 if n>3 else 0)
            if kind=="c": d.ellipse([ox-11,oy-11,ox+11,oy+11],fill=col)
            elif kind=="s": rr(d,[ox-11,oy-11,ox+11,oy+11],4,fill=col)
            else: d.polygon([(ox,oy-13),(ox+14,oy+11),(ox-14,oy+11)],fill=col)
    for i in range(4):
        x=575+i*78; pressed=(p>=2 and i==2)
        d.ellipse([x,360,x+52,412],fill="#f3e1da",outline=INK if pressed else "#b9a08f",width=4 if pressed else 2)
        txt(d,(x+26,386),str(i+1),17,fill=INK,bold=True,anchor="mm")
    if p>=2: txt(d,(885,386),"press 3",15,fill="#a44f3f",bold=True,anchor="lm")

GAMES=[
 dict(n=1,slug="game1-pattern",accent=TEAL,scene=scene1,title="Pattern Memory",sub="Pattern Lanterns · ages 6–11",
      steps=[("LOOK","The robot face lights 2–8 lanterns for 3 seconds. Just watch — hands in lap."),
             ("REMEMBER","Lights go out. Hold the picture in your head. No drawing, no naming out loud."),
             ("REBUILD","Tap the same squares on the blank grid, then press the green confirm button."),
             ("SEE YOUR SCORE","Span = most lanterns you rebuilt exactly. Try 3 of 8 is shown — no timer pressure.")]),
 dict(n=2,slug="game2-reaction",accent=CORAL,scene=scene2,title="Robot Reflex",sub="Reaction Time · ages 6–11",
      steps=[("WAIT","Robot waits a random 1.2–3 s. Hands still — guessing early is a miss."),
             ("FLASH!","The face flashes the symbol + colour. Press the matching big button as fast as you can."),
             ("TIMED ON THE ROBOT","Time is stamped on the robot, not the tablet — so the score is fair to the millisecond."),
             ("YOUR SCORE","Median of correct presses + accuracy. Fast-but-wrong does not count as fast.")]),
 dict(n=3,slug="game3-spatial",accent=BLUE,scene=scene3,title="Spatial Memory",sub="Comet Trail · ages 6–11",
      steps=[("WATCH","Nine pads light up one by one — a comet trail across the constellation."),
             ("HOLD THE ORDER","It is a path, not a set of places. Order is the whole game."),
             ("REPEAT","Tap the same pads in the same order: 1 → 2 → 3 → 4 → 5 …"),
             ("YOUR SCORE","Maximum correct sequence span. A new layout = a new game version.")]),
 dict(n=4,slug="game4-shape",accent=SUN,scene=scene4,title="Shape Sorting",sub="Shape Shift · ages 4–8",
      steps=[("SORT BY COLOUR","Cards land one at a time. Yellow left, blue right — press the bin button."),
             ("RULE CHANGES!","Same cards. Now sort by SHAPE: star left, droplet right."),
             ("LET GO OF RULE 1","The old habit now makes “wrong” answers — that switch cost is measured."),
             ("YOUR SCORE","Post-switch accuracy + switch cost. No feedback shout during scored trials.")]),
 dict(n=5,slug="game5-maze",accent=GREEN,scene=scene5,title="Maze Planning",sub="Quiet Maze · ages 6–11",
      steps=[("STUDY THE MAZE","Look at the copper-tape maze. Find the one true route from START to GOAL."),
             ("DRAW YOUR PLAN","Draw the route with your finger on the tablet. One erase allowed."),
             ("TRACE IT","Trace your plan on the board with the grounded stylus. A wall tick = contact, never a shock."),
             ("YOUR SCORE","Plan excess length + wall contacts + completion. The plan is the hypothesis.")]),
 dict(n=6,slug="game6-stroop",accent=VIOLET,scene=scene6,title="Stroop — Day / Night",sub="See one thing, press its opposite · ages 4–8",
      steps=[("PRACTICE: COPY","See a sun → press SUN. See a moon → press MOON. Until the rule is boring."),
             ("NOW THE OPPOSITE","See a sun → press MOON. See a moon → press SUN. One press only."),
             ("NO RIGHT-ANSWER SOUND","No buzzer, no cheer during scored trials — the conflict is the measurement."),
             ("YOUR SCORE","Opposite-block accuracy and interference cost vs. the copy block.")]),
 dict(n=7,slug="game7-attention",accent="#2f7e82",scene=scene7,title="Beacon Watch",sub="Attention · ages 6–11",
      steps=[("WATCH THE SEA","The face is mostly blue dots. Nothing happens for a long time. That is the game."),
             ("GOLD = PRESS GREEN","Only the rare gold diamond counts. Blue, white, amber = hands still."),
             ("NO WARNING SOUND","The beacon never announces itself. Staying ready is the skill."),
             ("YOUR SCORE","Hit rate, false alarms, and reaction-time wobble over 48 windows.")]),
 dict(n=8,slug="game8-reasoning",accent="#a44f3f",scene=scene8,title="Missing Piece",sub="Number & Pattern · ages 6–11 · original items",
      steps=[("STUDY THE RULE","3 × 3 grid: shape changes down the rows, count changes across."),
             ("ONE CELL IS EMPTY","The bottom-right piece is missing. Work out what completes the pattern."),
             ("CHOOSE 1–4","Press the numbered button that matches your answer. No timer shown."),
             ("YOUR SCORE","Item accuracy by level + error type. Original items only — no IQ score.")]),
]

def render_frame(g,phase,prog,W=960,H=540):
    img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img); u=W/960
    # pale accent band top
    d.rectangle([0,0,W,int(14*u)],fill=g["accent"])
    g["scene"](d,img,phase,prog)
    cap=g["steps"][phase]
    caption(img,phase+1,cap[0],cap[1],g["accent"])
    return img

def make_gif(g):
    frames=[]
    for ph in range(4):
        for f in range(6):
            fr=render_frame(g,ph,f/6)
            frames.append(fr)
    out=os.path.join(ROOT,"assets","demos",g["slug"]+"-demo.gif")
    frames[0].convert("P",palette=Image.ADAPTIVE,colors=160).save(out,save_all=True,
        append_images=[x.convert("P",palette=Image.ADAPTIVE,colors=160) for x in frames[1:]],
        duration=140,loop=0,optimize=True)
    print(out, os.path.getsize(out)//1024,"KB")

def wrap2(s,n=34):
    words=s.split(); lines=[]; cur=""
    for w in words:
        if len(cur)+len(w)+1>n and cur: lines.append(cur); cur=w
        else: cur=(cur+" "+w).strip()
    if cur: lines.append(cur)
    return lines[:2]

def make_poster(g):
    import textwrap
    W,H=1200,675
    img=render_frame(g,3,1.0).resize((726,408),Image.LANCZOS)
    poster=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(poster)
    d.rectangle([0,0,W,18],fill=g["accent"])
    txt(d,(52,44),g["title"].upper(),44,fill=INK,bold=True,serif=True)
    txt(d,(54,102),g["sub"],20,fill=g["accent"],bold=True)
    y=158
    for i,(t,s) in enumerate(g["steps"]):
        d.ellipse([54,y,96,y+42],fill=g["accent"]); txt(d,(75,y+21),str(i+1),19,fill="#fff",bold=True,anchor="mm")
        txt(d,(112,y),t,18,fill=INK,bold=True)
        for j,line in enumerate(textwrap.wrap(s,32)):
            txt(d,(112,y+24+j*19),line,14,fill=MUT)
        y+=86
    txt(d,(54,512),"Real use: watch film → rule out loud.",14,fill=MUT)
    txt(d,(54,534),"Then score test only. Stop if tired.",14,fill=MUT)
    poster.paste(img,(430,150))
    d.rounded_rectangle([430,150,430+726,150+408],radius=10,outline=g["accent"],width=4)
    txt(d,(54,592),"Smart Educational Robot V1 · educational play — not an IQ test",16,fill=MUT,bold=True)
    out=os.path.join(ROOT,"assets","posters",g["slug"]+"-poster.png")
    poster.save(out); print(out, poster.size)

if __name__=="__main__":
    sel=[int(a) for a in sys.argv[1:]] or list(range(1,9))
    for g in GAMES:
        if g["n"] in sel:
            make_gif(g); make_poster(g)
