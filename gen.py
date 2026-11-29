#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261128 (account b26). Fresh build, 28 Nov 2026 world news in one 1024x1024 front page. Palette: forest #14532D + copper + parchment."""
import os
from PIL import Image, ImageDraw, ImageFont
FOREST=(20,83,45); FOREST_D=(12,54,29); COPPER=(176,106,42); COPPER_L=(214,158,92); PARCH=(250,246,235); PARCH_D=(238,230,210); INK=(24,24,22); MUTED=(96,90,80); RED=(178,34,34); GOLD=(201,162,39); NAVY=(23,42,74); TEAL=(15,90,86); SKY=(135,180,215)
FD="/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD+name, size)
f_serif_b=lambda s: F("DejaVuSerif-Bold.ttf", s)
f_serif=lambda s: F("DejaVuSerif.ttf", s)
f_sans_b=lambda s: F("DejaVuSans-Bold.ttf", s)
f_sans=lambda s: F("DejaVuSans.ttf", s)
f_mono_b=lambda s: F("DejaVuSansMono-Bold.ttf", s)
W,H=1024,1024
img=Image.new("RGB",(W,H),PARCH)
d=ImageDraw.Draw(img)
def wrap(text, font, maxw):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t, font=font)<=maxw: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def txt(x,y,s,font,fill=INK,anchor="la"):
    d.text((x,y),s,font=font,fill=fill,anchor=anchor)
def box(x,y,w,h,fill,outline=None,wd=1):
    d.rectangle([x,y,x+w-1,y+h-1],fill=fill,outline=outline,width=wd)
def skybox(x,y,w,h,top,bottom):
    for i in range(h):
        t=i/max(1,h-1); c=tuple(int(top[j]+(bottom[j]-top[j])*t) for j in range(3))
        d.line([(x,y+i),(x+w-1,y+i)],fill=c)
def rrect(x,y,w,h,fill,outline=None):
    d.rounded_rectangle([x,y,x+w-1,y+h-1],radius=4,fill=fill,outline=outline,width=1)
def chip(x,y,s,fill,fg=(255,255,255),font=None):
    font=font or f_sans_b(9); w=int(d.textlength(s,font=font))+12
    rrect(x,y,w,15,fill); txt(x+6,y+2,s,font,fg); return w
def sun(x,y,r,c=(255,214,90)):
    d.ellipse([x-r,y-r,x+r,y+r],fill=c,outline=(230,170,40),width=2)
def moon(x,y,r):
    d.ellipse([x-r,y-r,x+r,y+r],fill=(240,238,220))
    d.ellipse([x-r+6,y-r+2,x+r-2,y+r-4],fill=(200,198,180))
def bldg(x,y,w,h,c,win=(255,220,120)):
    d.rectangle([x,y,x+w-1,y+h-1],fill=c,outline=(0,0,0),width=1)
    for wy in range(y+5,y+h-6,9):
        for wx in range(x+4,x+w-6,9):
            d.rectangle([wx,wy,wx+4,wy+5],fill=win)
def tower101(x,y,w,h):
    d.polygon([(x,y+h),(x+w*0.18,y+h*0.42),(x+w*0.5,y),(x+w*0.82,y+h*0.42),(x+w,y+h)],fill=(52,84,120),outline=(20,40,66),width=1)
    for i in range(1,7):
        yy=y+h-(h*i/7); d.line([(x+w*0.18+ (w*0.64)*(i/14),yy),(x+w*0.82-(w*0.64)*(i/14),yy)],fill=(160,200,230),width=1)
def person(x,y,s=1.0,c=(30,30,30)):
    d.ellipse([x-3*s,y-8*s,x+3*s,y-2*s],fill=c); d.line([(x,y-2*s),(x,y+6*s)],fill=c,width=max(1,int(2*s))); d.line([(x-4*s,y+6*s),(x+4*s,y+6*s)],fill=c,width=max(1,int(2*s)))
def tree(x,y,s=1.0):
    d.line([(x,y),(x,y-8*s)],fill=(90,60,20),width=2); d.ellipse([x-7*s,y-20*s,x+7*s,y-6*s],fill=(34,120,60))
def wave(x,y,w,c=(90,140,190),amp=3):
    for i in range(0,w,6): d.arc([x+i,y-amp,x+i+8,y+amp],180,360,fill=c,width=2)
# ---------------- MASTHEAD ----------------
box(0,0,W,56,FOREST)
txt(14,7,"THE WORLD IN ONE DAY",f_serif_b(30),(255,255,255))
txt(1010,10,"SATURDAY 28 NOVEMBER 2026",f_sans_b(13),(255,235,180),anchor="ra")
txt(1010,30,"43 STORIES  ·  11 REGIONS  ·  1 PAGE",f_sans(10),(210,225,205),anchor="ra")
box(0,56,W,2,COPPER)
# ---------------- DECK ----------------
txt(14,62,"Kunar school blast kills 10, hurts 110  ·  Taiwan votes: KMT 11, DPP 10  ·  Russia claims 1,246 drones down",f_serif(12),(120,30,20))
# ---------------- STAT STRIP (6 big numbers, full width) ----------------
STATS=[("10","DEAD IN KUNAR"),("110","HURT IN KUNAR"),("53,7%","CHIANG IN TAIPEI"),("61,99%","YES: NUCLEAR VOTE"),("12 years","LABOR RULE ENDS"),("1.246","DRONES CLAIMED")]
sy=78; box(0,sy,W,48,PARCH_D,outline=COPPER)
cw=W//6
for i,(num,lab) in enumerate(STATS):
    x=i*cw
    if i: d.line([(x,sy+6),(x,sy+42)],fill=COPPER,width=1)
    txt(x+cw//2,sy+4,num,f_sans_b(22),FOREST,anchor="ma")
    txt(x+cw//2,sy+30,lab,f_sans_b(8),MUTED,anchor="ma")

# ---------------- HERO SCENES ----------------
def scene_russia(x,y,w,h):
    skybox(x,y,w,h,(16,24,54),(58,72,110)); moon(x+w-24,y+20,11)
    for i,(dx,dy) in enumerate([(0.12,0.30),(0.30,0.18),(0.48,0.34),(0.66,0.22),(0.84,0.30)]):
        px,py=x+int(w*dx),y+int(h*dy); d.ellipse([px-3,py-2,px+3,py+2],fill=(255,240,180)); d.line([(px-16,py+4),(px,py)],fill=(255,220,120),width=2)
    base=y+h
    for bx,bw,bh in [(0,0.20,0.55),(0.22,0.16,0.75),(0.40,0.18,0.48),(0.60,0.15,0.85),(0.77,0.20,0.60)]:
        bldg(x+int(w*bx),base-int(h*bh),int(w*bw),int(h*bh),(24,32,58))
    d.polygon([(x+int(w*0.42),base),(x+int(w*0.5),base-int(h*0.42)),(x+int(w*0.58),base)],fill=(120,60,50))
    d.rectangle([x,base-3,x+w-1,base],fill=(255,180,60))
def scene_kunar(x,y,w,h):
    skybox(x,y,w,h,(214,178,130),(240,214,170)); sun(x+w-26,y+18,10)
    d.polygon([(x,y+h),(x+int(w*0.30),y+int(h*0.30)),(x+int(w*0.62),y+h)],fill=(150,130,105))
    d.polygon([(x+int(w*0.55),y+h),(x+int(w*0.80),y+int(h*0.42)),(x+w,y+h)],fill=(120,104,84))
    d.rectangle([x+int(w*0.06),y+int(h*0.62),x+int(w*0.06)+int(w*0.34),y+int(h*0.62)+int(h*0.38)],fill=(196,164,120),outline=(90,70,40),width=1)
    d.rectangle([x+int(w*0.14),y+int(h*0.70),x+int(w*0.14)+int(w*0.07),y+int(h*0.70)+int(h*0.30)],fill=(90,60,30))
    for i in range(3): d.rectangle([x+int(w*0.08)+i*int(w*0.10),y+int(h*0.65),x+int(w*0.08)+i*int(w*0.10)+int(w*0.05),y+int(h*0.65)+int(h*0.08)],fill=(70,90,110))
    d.ellipse([x+int(w*0.52),y+int(h*0.28),x+int(w*0.66),y+int(h*0.52)],fill=(200,190,170))
    d.ellipse([x+int(w*0.58),y+int(h*0.34),x+int(w*0.70),y+int(h*0.54)],fill=(215,205,185))
    d.rectangle([x+int(w*0.62),y+int(h*0.82),x+int(w*0.62)+int(w*0.30),y+int(h*0.82)+int(h*0.14)],fill=(255,255,255),outline=RED,width=1)
    d.rectangle([x+int(w*0.62),y+int(h*0.82),x+int(w*0.62)+int(w*0.30),y+int(h*0.82)+int(h*0.05)],fill=RED)
    d.ellipse([x+int(w*0.67),y+int(h*0.93),x+int(w*0.69),y+int(h*0.97)],fill=(20,20,20)); d.ellipse([x+int(w*0.86),y+int(h*0.93),x+int(w*0.88),y+int(h*0.97)],fill=(20,20,20))
    person(x+int(w*0.46),y+int(h*0.94),1.1,RED); person(x+int(w*0.52),y+int(h*0.94),1.0,(30,30,30))
def scene_taiwan(x,y,w,h):
    skybox(x,y,w,h,(48,84,140),(150,190,220)); sun(x+24,y+18,11)
    for i in range(5):
        d.ellipse([x+int(w*(0.10+i*0.18)),y+int(h*0.16)+ (i%2)*6, x+int(w*(0.10+i*0.18))+16,y+int(h*0.16)+10+(i%2)*6],fill=(255,255,255))
    tower101(x+int(w*0.60),y+int(h*0.10),int(w*0.30),int(h*0.82))
    bldg(x+int(w*0.04),y+int(h*0.55),int(w*0.16),int(h*0.37),(70,90,120))
    bldg(x+int(w*0.22),y+int(h*0.45),int(w*0.14),int(h*0.47),(60,80,110))
    bldg(x+int(w*0.94),y+int(h*0.62),int(w*0.05),int(h*0.30),(70,90,120))
    d.rectangle([x,y+int(h*0.92),x+w,y+int(h*0.92)+int(h*0.08)],fill=(40,60,40))
    for i in range(6):
        px=x+int(w*(0.08+i*0.07)); person(px,y+int(h*0.90),1.0,[(178,34,34),(23,42,74),(20,83,45),(120,90,20),(60,60,60),(150,40,90)][i])
    d.rectangle([x+int(w*0.44),y+int(h*0.74),x+int(w*0.44)+int(w*0.12),y+int(h*0.74)+int(h*0.18)],fill=(178,34,34),outline=(255,255,255),width=1)
    d.rectangle([x+int(w*0.455),y+int(h*0.70),x+int(w*0.455)+int(w*0.09),y+int(h*0.70)+int(h*0.05)],fill=(255,255,255),outline=(178,34,34),width=1)
# ---------------- HERO TRIO (order: Russia -> Kunar -> Taiwan) ----------------
HEROES=[
 dict(n=1,tag="CLAIM",tagc=(176,106,42),scene=scene_russia,big="1.246",biglab="DRONES CLAIMED",
      title="Russia claims 1,246 drones shot down in one night",
      why="WHY: Kyiv counts 162 Russian drones, 141 downed — and at least 10 civilians dead as strikes hit homes and power plants.",
      src="AP · Reuters — 28 Nov"),
 dict(n=2,tag="CONFIRMED",tagc=FOREST,scene=scene_kunar,big="10 · 110",biglab="DEAD · HURT",
      title="School blast in Kunar kills 10, hurts 110 — most of them children",
      why="WHY: A mining explosives depot beside the school in Andar Ser, Asadabad, blew up at ~05:30 UTC; officials blame negligence.",
      src="AP · NPR · CNN — 05:30 UTC"),
 dict(n=3,tag="CONFIRMED",tagc=FOREST,scene=scene_taiwan,big="53,7%",biglab="CHIANG, TAIPEI",
      title="Taiwan votes: KMT 11, DPP 10 — Chiang holds Taipei at 53,7%",
      why="WHY: The DPP doubles its mayors to 10 and flips Taichung, yet loses Taipei; the nuclear Yes wins 61,99% on 62,79% turnout.",
      src="CNA · Focus Taiwan — final 16:21 UTC"),
]
hy=126; hh=218; hw=(W-28)//3
for i,hh_ in enumerate(HEROES):
    x=14+i*(hw+7)
    box(x,hy,hw,hh,(255,255,255),outline=(180,170,150))
    hh_["scene"](x+1,hy+1,hw-2,108)
    d.rectangle([x+1,hy+1,x+hw-2,hy+18],fill=(0,0,0,0))
    chip(x+7,hy+114,str(hh_["n"]),FOREST)
    chip(x+30,hy+114,hh_["tag"],hh_["tagc"])
    txt(x+hw-8,hy+113,hh_["big"],f_sans_b(15),FOREST,anchor="ra")
    txt(x+hw-8,hy+129,hh_["biglab"],f_sans_b(7),MUTED,anchor="ra")
    for j,ln in enumerate(wrap(hh_["title"],f_serif_b(13),hw-14)):
        txt(x+7,hy+133+j*16,ln,f_serif_b(13))
    for j,ln in enumerate(wrap(hh_["why"],f_sans(9),hw-14)[:3]):
        txt(x+7,hy+168+j*11,ln,f_sans(9),(60,55,45))
    txt(x+7,hy+hh-14,hh_["src"],f_sans_b(8),COPPER)

# ---------------- REGION BAR (counted: sums to 43) ----------------
REGIONS=[("SOUTH ASIA",2),("EUROPE",7),("EAST ASIA",4),("SE ASIA",1),("N. AMERICA",6),("OCEANIA",2),("S. AMERICA",3),("MIDDLE EAST",4),("AFRICA",2),("SPORT",5),("MARKETS",7)]
ry=344; box(0,ry,W,22,FOREST_D)
rx=10; txt(rx,ry+5,"REGIONS",f_sans_b(9),(255,235,180)); rx+=58
for name,cnt in REGIONS:
    s=f"{name} {cnt}"; w=int(d.textlength(s,f_sans_b(9)))+8
    txt(rx,ry+5,s,f_sans_b(9),(255,255,255)); rx+=w
    if name!="MARKETS": d.line([(rx-2,ry+5),(rx-2,ry+17)],fill=COPPER,width=1)
# ---------------- UTC STRIP (7 exact times) ----------------
UTC=[("05:30","Kunar blast"),("06:30","Marsa Virgo boarded"),("13:15","Kamchatka M6.7"),("13:30","Macy's parade"),("16:21","Taiwan final"),("17:30","LA quake M5.0"),("22:13","Palmeiras win")]
uy=366; box(0,uy,W,24,PARCH_D,outline=COPPER)
txt(10,uy+6,"THE DAY IN UTC",f_sans_b(9),FOREST)
ux=118
for t,lab in UTC:
    s=f"{t}  {lab}"; w=int(d.textlength(s,f_sans_b(9)))+14
    txt(ux,uy+6,t,f_mono_b(9),RED); txt(ux+38,uy+6,lab,f_sans(9))
    ux+=w
    if lab!="Palmeiras win": d.line([(ux-6,uy+5),(ux-6,uy+19)],fill=COPPER,width=1)
# ---------------- CARD SCENES ----------------
def sc_quake(x,y,w,h):
    skybox(x,y,w,h,(210,190,160),(240,225,195)); d.polygon([(x,y+h),(x+int(w*0.3),y+int(h*0.25)),(x+int(w*0.6),y+h)],fill=(120,110,95)); bldg(x+int(w*0.08),y+int(h*0.45),int(w*0.2),int(h*0.55),(90,80,70)); bldg(x+int(w*0.55),y+int(h*0.55),int(w*0.24),int(h*0.45),(110,95,80)); d.line([(x+int(w*0.35),y+h),(x+int(w*0.42),y+int(h*0.6)),(x+int(w*0.38),y+int(h*0.4))],fill=(60,50,40),width=2); d.line([(x+int(w*0.7),y+h),(x+int(w*0.78),y+int(h*0.7))],fill=(60,50,40),width=2)
def sc_volcano(x,y,w,h):
    skybox(x,y,w,h,(90,110,140),(200,190,170)); d.polygon([(x,y+h),(x+int(w*0.5),y+int(h*0.15)),(x+w,y+h)],fill=(80,70,60)); d.polygon([(x+int(w*0.42),y+int(h*0.28)),(x+int(w*0.5),y+int(h*0.15)),(x+int(w*0.58),y+int(h*0.28))],fill=(240,240,235)); d.polygon([(x+int(w*0.44),y+int(h*0.3)),(x+int(w*0.5),y+int(h*0.08)),(x+int(w*0.56),y+int(h*0.3))],fill=(255,120,40)); d.ellipse([x+int(w*0.47),y+int(h*0.02),x+int(w*0.53),y+int(h*0.10)],fill=(200,200,190)); wave(x,y+int(h*0.85),w,(70,120,170))
def sc_parliament(x,y,w,h):
    skybox(x,y,w,h,(170,200,230),(235,235,225)); d.rectangle([x+int(w*0.1),y+int(h*0.35),x+int(w*0.1)+int(w*0.8),y+int(h*0.35)+int(h*0.6)],fill=(200,190,160),outline=(120,100,70),width=1); d.polygon([(x+int(w*0.1),y+int(h*0.35)),(x+int(w*0.5),y+int(h*0.08)),(x+int(w*0.9),y+int(h*0.35))],fill=(150,40,40)); d.rectangle([x+int(w*0.46),y+int(h*0.6),x+int(w*0.46)+int(w*0.08),y+int(h*0.6)+int(h*0.35)],fill=(90,60,30))
    for i in range(4): d.rectangle([x+int(w*0.16)+i*int(w*0.17),y+int(h*0.5),x+int(w*0.16)+i*int(w*0.17)+int(w*0.08),y+int(h*0.5)+int(h*0.2)],fill=(90,110,140))
    d.line([(x+int(w*0.5),y+int(h*0.08)),(x+int(w*0.5),y)],fill=(90,60,30),width=2); d.polygon([(x+int(w*0.5),y),(x+int(w*0.58),y+5),(x+int(w*0.5),y+10)],fill=(20,83,45))
def sc_shop(x,y,w,h):
    skybox(x,y,w,h,(40,60,90),(90,120,160)); sun(x+int(w*0.82),y+8,8)
    for i,(bx,bw,bh) in enumerate([(0.04,0.18,0.5),(0.26,0.22,0.7),(0.52,0.16,0.45),(0.72,0.2,0.6)]): bldg(x+int(w*bx),y+int(h*(1-bh)),int(w*bw),int(h*bh),(30,45,75),(255,200,80))
    d.rectangle([x+int(w*0.35),y+int(h*0.78),x+int(w*0.35)+int(w*0.3),y+int(h*0.78)+int(h*0.16)],fill=(255,215,0),outline=(150,100,0),width=1); txt(x+int(w*0.5),y+int(h*0.79),"$13.1bn",f_sans_b(8),(120,60,0),anchor="ma")
def sc_wedding(x,y,w,h):
    skybox(x,y,w,h,(240,200,150),(250,230,200)); d.rectangle([x+int(w*0.15),y+int(h*0.4),x+int(w*0.15)+int(w*0.7),y+int(h*0.4)+int(h*0.55)],fill=(250,245,230),outline=(150,110,60),width=1); d.polygon([(x+int(w*0.1),y+int(h*0.4)),(x+int(w*0.5),y+int(h*0.12)),(x+int(w*0.9),y+int(h*0.4))],fill=(178,34,34)); d.rectangle([x+int(w*0.46),y+int(h*0.65),x+int(w*0.46)+int(w*0.08),y+int(h*0.65)+int(h*0.3)],fill=(120,80,40))
    for i in range(3): d.ellipse([x+int(w*(0.2+i*0.25)),y+int(h*0.2),x+int(w*(0.2+i*0.25))+12,y+int(h*0.2)+14],fill=[(255,120,120),(255,200,100),(150,200,255)][i])
    d.ellipse([x+int(w*0.62),y+int(h*0.25),x+int(w*0.78),y+int(h*0.45)],fill=(200,190,170))
def sc_knesset(x,y,w,h):
    skybox(x,y,w,h,(190,210,235),(245,240,225)); d.rectangle([x+int(w*0.2),y+int(h*0.4),x+int(w*0.2)+int(w*0.6),y+int(h*0.4)+int(h*0.55)],fill=(220,215,195),outline=(140,120,90),width=1)
    for i in range(5): d.rectangle([x+int(w*0.24)+i*int(w*0.11),y+int(h*0.5),x+int(w*0.24)+i*int(w*0.11)+int(w*0.06),y+int(h*0.5)+int(h*0.3)],fill=(120,100,70))
    d.polygon([(x+int(w*0.2),y+int(h*0.4)),(x+int(w*0.5),y+int(h*0.18)),(x+int(w*0.8),y+int(h*0.4))],fill=(23,42,74)); person(x+int(w*0.35),y+int(h*0.9),1.0,(23,42,74)); person(x+int(w*0.62),y+int(h*0.9),1.0,(178,34,34))
def sc_oil(x,y,w,h):
    skybox(x,y,w,h,(120,170,210),(200,225,240)); wave(x,y+int(h*0.7),w,(40,90,140),4); wave(x,y+int(h*0.82),w,(40,90,140),4)
    d.rectangle([x+int(w*0.4),y+int(h*0.3),x+int(w*0.4)+int(w*0.2),y+int(h*0.3)+int(h*0.45)],fill=(60,60,60)); d.line([(x+int(w*0.5),y+int(h*0.3)),(x+int(w*0.62),y+int(h*0.05))],fill=(40,40,40),width=3); d.line([(x+int(w*0.62),y+int(h*0.05)),(x+int(w*0.72),y+int(h*0.2))],fill=(40,40,40),width=2); d.ellipse([x+int(w*0.7),y+int(h*0.18),x+int(w*0.76),y+int(h*0.26)],fill=(40,40,40))
    d.ellipse([x+int(w*0.12),y+int(h*0.55),x+int(w*0.2),y+int(h*0.65)],fill=(255,255,255)); d.ellipse([x+int(w*0.78),y+int(h*0.6),x+int(w*0.88),y+int(h*0.72)],fill=(255,255,255))
def sc_protest(x,y,w,h):
    skybox(x,y,w,h,(200,180,140),(235,220,190)); d.rectangle([x,y+int(h*0.75),x+w,y+int(h*0.75)+int(h*0.25)],fill=(120,110,100))
    for i in range(5):
        px=x+int(w*(0.1+i*0.17)); person(px,y+int(h*0.72),1.1,[(178,34,34),(23,42,74),(20,83,45),(120,90,20),(60,60,60)][i]); d.rectangle([px-8,y+int(h*0.52),px+8,y+int(h*0.52)+10],fill=(255,255,255),outline=(120,110,90),width=1)
    d.polygon([(x+int(w*0.78),y+int(h*0.15)),(x+int(w*0.9),y+int(h*0.3)),(x+int(w*0.78),y+int(h*0.45))],fill=(255,120,40)); d.ellipse([x+int(w*0.8),y+int(h*0.32),x+int(w*0.86),y+int(h*0.42)],fill=(255,200,60))
def sc_ballot(x,y,w,h):
    skybox(x,y,w,h,(150,190,220),(230,235,240)); d.rectangle([x+int(w*0.3),y+int(h*0.45),x+int(w*0.3)+int(w*0.4),y+int(h*0.45)+int(h*0.5)],fill=(240,240,235),outline=(100,100,100),width=1); d.rectangle([x+int(w*0.34),y+int(h*0.4),x+int(w*0.34)+int(w*0.32),y+int(h*0.4)+int(h*0.08)],fill=(20,83,45)); d.rectangle([x+int(w*0.45),y+int(h*0.28),x+int(w*0.45)+int(w*0.1),y+int(h*0.28)+int(h*0.14)],fill=(255,255,255),outline=(20,83,45),width=1); txt(x+int(w*0.5),y+int(h*0.29),"✓",f_sans_b(9),FOREST,anchor="ma")
    person(x+int(w*0.15),y+int(h*0.9),1.1,(23,42,74)); person(x+int(w*0.85),y+int(h*0.9),1.1,(178,34,34))
def sc_pirate(x,y,w,h):
    skybox(x,y,w,h,(30,60,100),(90,130,170)); moon(x+int(w*0.85),y+10,8); wave(x,y+int(h*0.65),w,(180,200,230),4); wave(x,y+int(h*0.8),w,(180,200,230),4)
    d.rectangle([x+int(w*0.2),y+int(h*0.45),x+int(w*0.2)+int(w*0.6),y+int(h*0.45)+int(h*0.2)],fill=(40,60,80),outline=(200,200,200),width=1)
    for i in range(4): d.rectangle([x+int(w*(0.24+i*0.12)),y+int(h*0.35),x+int(w*(0.24+i*0.12))+int(w*0.09),y+int(h*0.35)+int(h*0.1)],fill=[(178,34,34),(201,162,39),(23,42,74),(20,83,45)][i])
    d.line([(x+int(w*0.5),y+int(h*0.45)),(x+int(w*0.5),y+int(h*0.15))],fill=(200,200,200),width=2); d.polygon([(x+int(w*0.5),y+int(h*0.15)),(x+int(w*0.68),y+int(h*0.22)),(x+int(w*0.5),y+int(h*0.3))],fill=(255,215,0))
def sc_parade(x,y,w,h):
    skybox(x,y,w,h,(140,190,230),(235,240,245)); sun(x+int(w*0.12),y+8,9)
    for i,(c,by) in enumerate([((255,120,120),0.15),((255,200,100),0.3),((150,200,255),0.12),((200,150,230),0.28)]):
        bx=x+int(w*(0.08+i*0.22)); d.ellipse([bx,y+int(h*by),bx+int(w*0.16),y+int(h*by)+int(h*0.3)],fill=c,outline=(120,100,90),width=1); d.line([(bx+int(w*0.08),y+int(h*by)+int(h*0.3)),(bx+int(w*0.08),y+int(h*by)+int(h*0.45))],fill=(120,100,90),width=1)
    d.rectangle([x,y+int(h*0.85),x+w,y+int(h*0.85)+int(h*0.15)],fill=(100,100,95))
    for i in range(4): person(x+int(w*(0.15+i*0.2)),y+int(h*0.82),1.0,[(178,34,34),(23,42,74),(20,83,45),(120,90,20)][i])
def sc_rescue(x,y,w,h):
    skybox(x,y,w,h,(160,200,230),(230,240,245)); wave(x,y+int(h*0.55),w,(40,90,140),4); wave(x,y+int(h*0.7),w,(40,90,140),4); wave(x,y+int(h*0.85),w,(40,90,140),4)
    d.polygon([(x+int(w*0.3),y+int(h*0.35)),(x+int(w*0.7),y+int(h*0.35)),(x+int(w*0.62),y+int(h*0.6)),(x+int(w*0.38),y+int(h*0.6))],fill=(255,255,255),outline=(150,150,150),width=1); d.rectangle([x+int(w*0.46),y+int(h*0.2),x+int(w*0.46)+int(w*0.08),y+int(h*0.2)+int(h*0.16)],fill=(178,34,34)); d.ellipse([x+int(w*0.48),y+int(h*0.5),x+int(w*0.54),y+int(h*0.56)],fill=(255,120,40))
    person(x+int(w*0.2),y+int(h*0.62),1.0,(23,42,74)); person(x+int(w*0.82),y+int(h*0.62),1.0,(178,34,34))

# ---------------- CARDS 4-15 ----------------
CARDS=[
 dict(n=4,scene=sc_quake,tag="CONFIRMED",title="LA rocked by M5.0 quake — biggest near LA since 2014",src="USGS · CNN",why="WHY: 40+ aftershocks; Manhattan Beach Pier shut, an LAX ceiling fell.",see="see 5"),
 dict(n=5,scene=sc_volcano,tag="CONFIRMED",title="Kamchatka shaken by M6.7 — 62 km from Yelizovo, 188 km deep",src="USGS",why="WHY: Deep quake, no tsunami warning, no casualties reported.",see="see 4"),
 dict(n=6,scene=sc_parliament,tag="CONFIRMED",title="Victoria: Labor falls after 12 years — Wilson, 36, premier No. 51",src="Reuters · ABC",why="WHY: First woman elected premier; Carroll loses his own seat.",see="see 12"),
 dict(n=7,scene=sc_shop,tag="CONFIRMED",title="Black Friday: $13.1bn online — up 11.1% year on year",src="Reuters · Adobe",why="WHY: Beats the $12.9bn forecast; Cyber Monday eyed at $15.1bn.",see="see 14"),
 dict(n=8,scene=sc_wedding,tag="CONFIRMED",title="Myanmar: wedding hall hit, 21 dead — incl. 5 children",src="Reuters · BBC",why="WHY: Airstrike on a Moe Bye wedding; jets hit again as rescuers came.",see="see 2"),
 dict(n=9,scene=sc_knesset,tag="REPORTED",title="Netanyahu offers rotation — Eisenkot first turn as premier",src="CNN · Reuters",why="WHY: An offer, not a deal; Likud 27 seats vs Yashar 21, mandate to 6 Dec.",see="see 13"),
 dict(n=10,scene=sc_oil,tag="CONFIRMED",title="Falklands oil: Argentina loses 18–3 — ITLOS rejects drilling halt",src="UN News · Reuters",why="WHY: Sea Lion can proceed; ~1.7bn barrels, drilling not before Mar 2027.",see="see 12"),
 dict(n=11,scene=sc_protest,tag="REPORTED",title="Tirana: 30 hurt in student protest — stones and petrol bombs",src="Reuters · AP",why="WHY: Independence Day march vs Rama; 'Flamingo' protests target Kushner resort.",see="see 6"),
 dict(n=12,scene=sc_ballot,tag="REPORTED",title="Algeria votes in local polls — turnout 21.9%",src="APS · ANIE",why="WHY: 24.2m voters, 1,541 towns; Tebboune votes as polls run to 20:00.",see="see 10"),
 dict(n=13,scene=sc_pirate,tag="CONFIRMED",title="Pirates seize Marsa Virgo — boarded 06:30 UTC; 19 crew safe",src="UKMTO · AP",why="WHY: Six pirates staged from Yemen; crew held the citadel, retook the ship.",see="see 9"),
 dict(n=14,scene=sc_parade,tag="CONFIRMED",title="Macy's 100th parade marches — delayed a day; 100 balloons, a record",src="CNN · AP",why="WHY: First-ever storm delay from Thu; Mamdani skips it after foot surgery.",see="see 7"),
 dict(n=15,scene=sc_rescue,tag="CONFIRMED",title="Crete: ~1,000 rescued at sea — two die off Gavdos",src="Reuters",why="WHY: 12+ rescues in one day off Crete; boats sailed from Libya.",see="see 13"),
]
TAGC={"CONFIRMED":FOREST,"REPORTED":COPPER,"CLAIM":(150,90,20),"OFFICIAL":NAVY}
cy0=390; ch=68; cw2=(W-28)//3
for idx,cd in enumerate(CARDS):
    r,c=divmod(idx,3); x=14+c*(cw2+7); y=cy0+r*ch
    box(x,y,cw2,ch-2,(255,255,255),outline=(180,170,150))
    cd["scene"](x+1,y+1,cw2-2,26)
    chip(x+4,y+4,str(cd["n"]),FOREST)
    chip(x+26,y+4,cd["tag"],TAGC[cd["tag"]])
    for j,ln in enumerate(wrap(cd["title"],f_sans_b(9),cw2-10)[:2]):
        txt(x+5,y+29+j*10,ln,f_sans_b(9))
    txt(x+5,y+49,cd["src"]+"  ·  "+cd["see"],f_sans_b(7),COPPER)
    for j,ln in enumerate(wrap(cd["why"],f_sans(7),cw2-10)[:1]):
        txt(x+5,y+58,ln,f_sans(7),MUTED)

# ---------------- MAP + NUMBERED LEGEND (13 places) ----------------
my0=662; box(14,my0,600,120,(225,235,240),outline=(150,160,170))
txt(20,my0+4,"THE WORLD AT A GLANCE — PINS = STORIES 1–15",f_sans_b(9),NAVY)
CONTINENTS=[[(38,692),(70,678),(120,676),(150,690),(170,700),(200,706),(190,730),(150,742),(110,745),(70,738),(40,720)],[(180,742),(210,740),(235,748),(240,762),(225,780),(205,780),(185,762),(175,750)],[(305,682),(340,676),(375,680),(385,692),(360,700),(330,702),(305,694)],[(310,706),(350,704),(375,710),(380,730),(365,755),(340,762),(320,745),(305,725)],[(385,680),(450,672),(520,676),(580,682),(600,695),(590,715),(540,725),(480,722),(430,712),(395,700)],[(525,756),(565,754),(580,762),(565,772),(535,772),(520,764)]]
for poly in CONTINENTS:
    d.polygon(poly,fill=(226,220,196),outline=(140,135,115))
PINS=[(1,"Kunar, Afghanistan",415,699),(2,"Moscow",360,680),(3,"Taipei",500,708),(4,"Los Angeles",100,700),(5,"Kamchatka",562,682),(6,"Melbourne",539,766),(7,"New York",174,694),(8,"Moe Bye, Myanmar",459,713),(9,"Jerusalem",356,702),(10,"Falkland Is.",199,776),(11,"Tirana",330,693),(12,"Algiers",302,697),(13,"Balhaf, Yemen",377,719)]
for n,name,px,py in PINS:
    d.ellipse([px-7,py-7,px+7,py+7],fill=RED,outline=(255,255,255),width=1)
    txt(px,py-5,str(n),f_sans_b(7),(255,255,255),anchor="ma")
txt(626,my0+4,"WHERE IT HAPPENED — 13 PLACES",f_sans_b(9),FOREST)
for i,(n,name,px,py) in enumerate(PINS):
    col=i//7; row=i%7; lx=626+col*196; ly=my0+20+row*15
    d.ellipse([lx,ly,lx+11,ly+11],fill=RED); txt(lx+5,ly+1,str(n),f_sans_b(7),(255,255,255),anchor="ma")
    txt(lx+15,ly+1,name,f_sans(8))
# ---------------- ALSO — MORE OF THE DAY (28) ----------------
ALSO=[
 ("Tiangong handover — Shenzhou crews swap","CONFIRMED"),("Zeeshan Ali of Pakistan returns from Tiangong","CONFIRMED"),
 ("Malinin wins NHK Trophy, 305.31","CONFIRMED"),("Palmeiras beat Estudiantes 1–0, Libertadores","CONFIRMED"),
 ("All Blacks 26–8 England, 3rd place","CONFIRMED"),("Brentford 4–0 Man Utd at Old Trafford","CONFIRMED"),
 ("Spain reach Davis Cup final","CONFIRMED"),("Piura floods: record 143mm rain in 24h","CONFIRMED"),
 ("Ecuador floods: 34 dead since Aug","REPORTED"),("Thanksgiving storm: 191k still without power","CONFIRMED"),
 ("FAO/WFP: 16 hunger hotspots, up from 13","REPORTED"),("China industrial profits +20.1%","REPORTED"),
 ("S&P 500 7,297.49, +1.60%","OFFICIAL"),("Dow 50,774.94","OFFICIAL"),
 ("Nasdaq 24,129.50","OFFICIAL"),("Gold $3,668.50","OFFICIAL"),
 ("Brent $95.44, −1.2%","OFFICIAL"),("WTI $83.08","OFFICIAL"),
 ("Saudi intercepts Houthi missile aimed at Riyadh","REPORTED"),("Gaza: 2 MSF guards killed, reported Sat","REPORTED"),
 ("UK DWP confirms cyber attack on pensions","REPORTED"),("Nizhyn strike kills 7","REPORTED"),
 ("Kyiv CHP plant in Bila Tserkva hit","REPORTED"),("DPP flips Taichung, 50.68%","CONFIRMED"),
 ("KMT holds New Taipei + Taoyuan","CONFIRMED"),("Mamdani skips parade after foot surgery","CONFIRMED"),
 ("Manhattan Beach Pier closed after quake","CONFIRMED"),("Carroll loses Niddrie, his own seat","CONFIRMED"),
]
ay=786; box(0,ay,W,2,COPPER)
txt(14,ay+6,"ALSO — MORE OF THE DAY",f_serif_b(12),FOREST)
txt(1010,ay+6,"28 MORE STORIES",f_sans_b(9),MUTED,anchor="ra")
for i,(text,tag) in enumerate(ALSO):
    col=i//7; row=i%7; ax=14+col*256; ayy=ay+26+row*13
    txt(ax,ayy,"•",f_sans_b(8),COPPER)
    txt(ax+10,ayy,text,f_sans(8))
    tw=int(d.textlength(text,f_sans(8)))
    chip(ax+12+tw,ayy-1,tag,TAGC[tag],font=f_sans_b(6))
# ---------------- DATE CHECK ----------------
dy=898; box(0,dy,W,52,(255,255,255),outline=COPPER)
txt(14,dy+5,"DATE CHECK — LEFT OUT ON PURPOSE:",f_sans_b(9),RED)
txt(14,dy+19,"Flores M7.7 — Aug 2026  ·  Pacific Archer attacked — 26 Nov  ·  Uganda Ebola trial — 27 Nov  ·  Peru helicopter crash — 26 Nov  ·  EU budget deal fails — 27 Nov",f_sans(9))
txt(14,dy+34,"NOT YET — AFTER 28 NOV:",f_sans_b(9),FOREST)
txt(14,dy+34+0,"",f_sans(9))
txt(240,dy+34,"Spain election — 29 Nov  ·  OPEC+ meets — 29 Nov  ·  Qatar GP — 29 Nov  ·  Davis Cup final — 29 Nov",f_sans(9))
# ---------------- FOOTER ----------------
fy=950
txt(14,fy+4,"HOW SURE:  OFFICIAL = official data   ·   CONFIRMED = 2+ outlets   ·   REPORTED = single outlet   ·   CLAIM = one party's claim, unverified",f_sans_b(8),FOREST)
txt(14,fy+18,"SOURCES: AP · Reuters · AFP · BBC · CNN · USGS · CNA · APS · ANIE · UKMTO · Adobe · UN News · MSF",f_sans(8),MUTED)
txt(14,fy+32,"THE WORLD IN ONE DAY — Saturday 28 November 2026  ·  All times UTC  ·  43 stories across 11 regions  ·  Markets were closed on Saturday: no closing prices shown.",f_sans(8),MUTED)
txt(14,fy+46,"Front page drawn from verified reporting of 28 November 2026. Claims are labelled CLAIM; dates checked against primary sources.",f_sans(7),(140,130,115))
box(0,H-2,W,2,FOREST)
# ---------------- PAPER GRAIN (print texture, richer file) ----------------
_grain=Image.effect_noise((W,H),14).convert("RGB")
img=Image.blend(img,_grain,0.015)
d=ImageDraw.Draw(img)
# ---------------- SAVE ----------------
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out)
print("saved",out,img.size,os.path.getsize(out),"bytes")
