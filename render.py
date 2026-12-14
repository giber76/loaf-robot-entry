"""Draw 'Loaf Achieved' - a flour-dusted kitchen robot hoisting its first
lopsided sourdough. Pillow only, supersampled 2x, no text, no fonts."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = H = 1024 * S
random.seed(7)
img = Image.new("RGB", (W, H), (247, 214, 170))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def ell(x, y, rx, ry, **kw): d.ellipse(box(x-rx, y-ry, x+rx, y+ry), **kw)
def rrect(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), sc(r), **kw)
def line(pts, fill, w): d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)

# ---- warm kitchen wall: vertical gradient ----
for y in range(0, 760):
    t = y / 760
    c = (int(252-28*t), int(226-42*t), int(184-46*t))
    d.line([(0, sc(y)), (W, sc(y))], fill=c)
# soft window light, upper left
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(-260, -300, 620, 520), fill=(255, 244, 200, 120))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(sc(60)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# window with morning sky + curtains (left, uncluttered)
rrect(58, 66, 300, 356, 26, fill=(255, 250, 238), outline=(176, 118, 74), width=sc(10))
rrect(78, 86, 280, 336, 16, fill=(255, 214, 150))
ell(232, 150, 42, 42, fill=(255, 240, 180))
poly([(78, 336), (150, 250), (215, 336)], fill=(232, 160, 110))
poly([(160, 336), (238, 262), (280, 336)], fill=(214, 138, 96))
line([(179, 86), (179, 336)], (255, 250, 238), 10)
line([(78, 211), (280, 211)], (255, 250, 238), 10)
poly([(58, 66), (118, 66), (96, 250), (58, 300)], fill=(214, 96, 82))
poly([(300, 66), (244, 66), (264, 250), (300, 300)], fill=(214, 96, 82))
for x in (76, 92, 282, 266):
    line([(x, 84), (x-6, 260)], (188, 76, 64), 5)

# shelf right: two jars + tiny plant, kept quiet
rrect(748, 470, 972, 490, 8, fill=(166, 106, 64))
for (x, h, c) in [(796, 92, (250, 240, 220)), (868, 70, (244, 196, 140))]:
    rrect(x-34, 470-h, x+34, 470, 14, fill=c, outline=(190, 140, 96), width=sc(4))
    rrect(x-38, 470-h-16, x+38, 470-h+4, 8, fill=(150, 92, 58))
poly([(918, 470), (966, 470), (956, 424), (928, 424)], fill=(205, 105, 76))
for a in (-50, -20, 15, 45):
    ex = 942 + 34*math.sin(math.radians(a)); ey = 424 - 44*math.cos(math.radians(a))
    line([(942, 428), (ex, ey)], (96, 150, 92), 7)
    ell(ex, ey, 15, 9, fill=(116, 172, 104))

# hanging utensils, far right edge hint
line([(952, 556), (952, 626)], (150, 92, 58), 7)
ell(952, 654, 24, 30, fill=(196, 120, 76), outline=(150, 92, 58), width=sc(4))

# ---- floor / counter ----
poly([(0, 760), (1024, 760), (1024, 1024), (0, 1024)], fill=(196, 128, 82))
for y in (812, 884, 956):
    line([(0, y), (1024, y)], (176, 110, 68), 5)
for x in (140, 420, 700, 940):
    line([(x, 760), (x-60, 1024)], (182, 116, 72), 4)
ell(512, 946, 390, 62, fill=(170, 100, 60, 90))          # soft ground shadow pool
# checked rug hint under robot
for i in range(6):
    poly([(252+i*88, 918), (340+i*88, 918), (322+i*88, 982), (234+i*88, 982)],
         fill=(232, 170, 128, 70) if i % 2 else (250, 222, 190, 70))

# flour sack slumped open, bottom left, spilling
poly([(104, 968), (96, 866), (128, 828), (214, 828), (240, 874), (228, 968)],
     fill=(240, 226, 196), outline=(196, 164, 120), width=sc(5))
poly([(128, 828), (214, 828), (226, 862), (116, 862)], fill=(222, 200, 164), outline=(196, 164, 120), width=sc(4))
ell(171, 836, 46, 20, fill=(255, 252, 246))               # flour mound in open sack
ell(150, 824, 24, 14, fill=(255, 252, 246))
ell(282, 944, 72, 25, fill=(255, 252, 246))               # spilled flour
ell(338, 960, 44, 16, fill=(255, 252, 246))
line([(171, 948), (171, 896)], (198, 150, 74), 5)         # wheat sprig, no text
for t in (0.2, 0.45, 0.7, 0.95):
    x = 171; y = 948 - 52*t
    ell(x-14, y, 14, 7, fill=(222, 176, 92)); ell(x+14, y, 14, 7, fill=(222, 176, 92))
ell(128, 918, 26, 16, fill=(255, 252, 246, 190))

# scattered flour footprints / dust on floor
for (x, y, r) in [(392, 972, 16), (648, 980, 19), (716, 944, 13), (330, 918, 11)]:
    ell(x, y, r, r*0.45, fill=(255, 252, 246, 170))

# ================= ROBOT =================
CX = 500
# tiptoe legs + big shoes (straining upward)
line([(CX-58, 806), (CX-74, 888)], (96, 110, 128), 34)
line([(CX+58, 806), (CX+82, 888)], (96, 110, 128), 34)
ell(CX-84, 904, 58, 26, fill=(214, 96, 82), outline=(168, 66, 54), width=sc(5))
ell(CX+94, 904, 58, 26, fill=(214, 96, 82), outline=(168, 66, 54), width=sc(5))
ell(CX-104, 894, 26, 10, fill=(255, 252, 246, 220))       # flour on shoes
ell(CX+76, 892, 22, 9, fill=(255, 252, 246, 220))

# body: rounded enamel capsule, cream + teal
rrect(CX-138, 560, CX+138, 828, 96, fill=(250, 240, 222), outline=(120, 128, 140), width=sc(7))
rrect(CX-138, 560, CX+138, 646, 96, fill=(94, 170, 168))
poly([(CX-138, 612), (CX+138, 612), (CX+138, 646), (CX-138, 646)], fill=(94, 170, 168))
ell(CX-72, 700, 44, 92, fill=(255, 252, 244, 110))        # enamel sheen

# apron: white, flour-dusted, pocket + heart-ish stitch (simple)
poly([(CX-96, 622), (CX+96, 622), (CX+118, 806), (CX-118, 806)], fill=(255, 253, 248), outline=(206, 188, 164), width=sc(5))
line([(CX-96, 622), (CX-58, 566)], (255, 253, 248), 16)
line([(CX+96, 622), (CX+58, 566)], (255, 253, 248), 16)
rrect(CX-52, 716, CX+52, 786, 14, fill=(255, 248, 236), outline=(222, 196, 168), width=sc(4))
# flour handprint on apron
ell(CX+58, 678, 20, 24, fill=(246, 238, 224))
for dx in (-20, -7, 7, 20):
    ell(CX+58+dx, 646-abs(dx)//3, 7, 13, fill=(246, 238, 224))
for (x, y, r) in [(CX-70, 664, 26), (CX+84, 752, 20), (CX-34, 792, 18), (CX+18, 648, 14)]:
    ell(x, y, r, r*0.6, fill=(250, 244, 232, 200))

# arms raised high, trembling with effort (motion ticks)
line([(CX-118, 606), (CX-212, 292)], (96, 110, 128), 36)
line([(CX+118, 606), (CX+222, 300)], (96, 110, 128), 36)
ell(CX-150, 540, 30, 30, fill=(120, 134, 150))            # shoulder joints
ell(CX+152, 540, 30, 30, fill=(120, 134, 150))
for (x, y) in [(CX-252, 330), (CX-240, 282), (CX+262, 338), (CX+252, 290)]:
    line([(x, y), (x + (14 if x < CX else -14), y-26)], (190, 130, 84), 7)

# head: big rounded square, teal ears, antenna with warm bulb
ell(CX-168, 452, 30, 44, fill=(94, 170, 168), outline=(70, 140, 138), width=sc(5))
ell(CX+168, 452, 30, 44, fill=(94, 170, 168), outline=(70, 140, 138), width=sc(5))
rrect(CX-164, 330, CX+164, 576, 92, fill=(252, 244, 228), outline=(120, 128, 140), width=sc(7))
# face screen
rrect(CX-128, 368, CX+128, 540, 70, fill=(52, 62, 78))
ell(CX-62, 412, 58, 34, fill=(96, 112, 134, 120))         # screen sheen
# antenna (bent, flour blob on bulb)
# chef hat, squashed to one side, floury
ell(CX-150, 356, 62, 40, fill=(255, 253, 248), outline=(214, 196, 172), width=sc(5))
ell(CX-184, 332, 38, 32, fill=(255, 253, 248), outline=(214, 196, 172), width=sc(5))
ell(CX-116, 330, 40, 34, fill=(255, 253, 248), outline=(214, 196, 172), width=sc(5))
rrect(CX-198, 356, CX-102, 388, 13, fill=(255, 248, 238), outline=(214, 196, 172), width=sc(4))
ell(CX-168, 322, 20, 12, fill=(255, 252, 246))

# face: LEFT eye big glowing hopeful, RIGHT eye squinting proud arc
ell(CX-58, 448, 30, 36, fill=(255, 214, 110))             # glow
ell(CX-58, 448, 19, 25, fill=(255, 240, 190))
ell(CX-64, 438, 7, 9, fill=(255, 255, 255))
d.arc(box(CX+26, 424, CX+92, 472), start=200, end=340, fill=(255, 214, 110), width=sc(13))
# raised proud brow over squint, hopeful brow over open eye
line([(CX-90, 404), (CX-36, 390)], (255, 214, 110), 9)
line([(CX+30, 398), (CX+90, 406)], (255, 214, 110), 9)
# grin: open, delighted, one tiny tooth
d.pieslice(box(CX-44, 472, CX+52, 548), start=8, end=172, fill=(255, 236, 210))
d.arc(box(CX-44, 472, CX+52, 548), start=8, end=172, fill=(255, 214, 110), width=sc(8))
ell(CX+4, 528, 22, 11, fill=(244, 138, 122))
# blush (through flour)
ell(CX-104, 496, 24, 14, fill=(244, 138, 122, 190))
ell(CX+108, 496, 24, 14, fill=(244, 138, 122, 190))
# flour dusted all over face/head: white patches + specks
for (x, y, r) in [(CX+118, 392, 30), (CX-122, 520, 24), (CX+96, 532, 18), (CX-130, 400, 16)]:
    ell(x, y, r, r*0.62, fill=(255, 252, 246, 215))
for _ in range(46):
    x = CX + random.randint(-150, 150); y = random.randint(340, 566)
    r = random.randint(3, 8); ell(x, y, r, r*0.7, fill=(255, 252, 246, 200))

# hands gripping board from below
ell(CX-218, 286, 34, 30, fill=(250, 240, 222), outline=(120, 128, 140), width=sc(5))
ell(CX+228, 294, 34, 30, fill=(250, 240, 222), outline=(120, 128, 140), width=sc(5))
for dx in (-18, 0, 18):
    ell(CX-218+dx, 260, 10, 16, fill=(250, 240, 222), outline=(120, 128, 140), width=sc(3))
    ell(CX+228+dx, 268, 10, 16, fill=(250, 240, 222), outline=(120, 128, 140), width=sc(3))

# ================= BOARD + LOPSIDED LOAF =================
# board tilted: left high, right dipping under the loaf's weight
poly([(176, 252), (862, 304), (856, 336), (182, 286)], fill=(196, 138, 84), outline=(150, 96, 56), width=sc(5))
line([(200, 274), (836, 322)], (172, 114, 68), 5)
ell(222, 268, 30, 9, fill=(255, 252, 246, 220))           # flour on board

# loaf: huge, sagging right, leaning like it will slide off
# body via overlapping ellipses clipped-ish by polygon silhouette
loaf = [(312, 262), (322, 190), (386, 128), (492, 100), (612, 110), (714, 152),
        (788, 218), (806, 286), (780, 322), (694, 330), (438, 312), (342, 298)]
poly(loaf, fill=(216, 142, 74), outline=(166, 98, 48), width=sc(6))
# sagging drip over right edge of board
poly([(694, 300), (806, 286), (816, 356), (784, 392), (744, 368), (718, 336)], fill=(206, 130, 66), outline=(166, 98, 48), width=sc(5))
ell(778, 386, 20, 14, fill=(206, 130, 66))
# golden top + pale belly shading
ell(524, 188, 216, 80, fill=(238, 176, 102, 200))
ell(474, 150, 148, 48, fill=(250, 202, 132, 200))
ell(636, 292, 128, 36, fill=(186, 112, 56, 160))
# scored slashes opening pale
for (x, y, a) in [(424, 188, -18), (544, 162, -12), (656, 188, -6)]:
    pts = []
    for t in range(-50, 51, 10):
        pts.append((x + t*math.cos(math.radians(a)), y + t*math.sin(math.radians(a)) + 0.004*t*t))
    line(pts, (252, 228, 186), 17)
    line(pts, (255, 244, 214), 8)
# flour dusting on loaf top
for _ in range(60):
    x = random.randint(350, 776); y = random.randint(116, 244)
    if ((x-544)/242)**2 + ((y-212)/112)**2 < 1:
        r = random.randint(4, 11); ell(x, y, r, r*0.6, fill=(255, 252, 246, 190))
# steam curls: fresh from oven
for (x, y) in [(438, 88), (586, 74), (706, 96)]:
    pts = [(x + 13*math.sin(t/20), y - t) for t in range(0, 52, 8)]
    line(pts, (255, 250, 240, 210), 9)
# sparkle of pride near loaf
for (x, y, r) in [(872, 196, 20), (168, 150, 15), (892, 300, 13)]:
    poly([(x, y-r), (x+r*0.28, y-r*0.28), (x+r, y), (x+r*0.28, y+r*0.28),
          (x, y+r), (x-r*0.28, y+r*0.28), (x-r, y), (x-r*0.28, y-r*0.28)], fill=(255, 214, 110))

# flour cloud puffs around robot (the lost fight)
for (x, y) in [(252, 652), (772, 632), (292, 520), (732, 508), (222, 764), (812, 758)]:
    for (dx, dy, r) in [(-30, 8, 24), (0, -6, 32), (32, 8, 24), (8, 14, 26)]:
        ell(x+dx, y+dy, r, r*0.72, fill=(255, 252, 246, 46))
for _ in range(90):                                        # airborne flour motes
    x = random.randint(120, 920); y = random.randint(180, 860); r = random.randint(2, 6)
    ell(x, y, r, r, fill=(255, 252, 246, random.randint(90, 190)))

# warm vignette
vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-240, -240, 1264, 1264), outline=(120, 64, 30, 110), width=sc(220))
img = Image.alpha_composite(img.convert("RGBA"), vig.filter(ImageFilter.GaussianBlur(sc(90)))).convert("RGB")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png", img.size)
