from PIL import Image, ImageDraw
import math, random
S=2; W=1024*S
img=Image.new("RGB",(W,W),(246,231,200)); d=ImageDraw.Draw(img,"RGBA")
def sc(p): return [(x*S,y*S) for x,y in p]
def ell(box,fill,outline=None,width=1): d.ellipse([box[0]*S,box[1]*S,box[2]*S,box[3]*S],fill=fill,outline=outline,width=int(width*S))
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle([box[0]*S,box[1]*S,box[2]*S,box[3]*S],radius=r*S,fill=fill,outline=outline,width=int(width*S))
def poly(p,fill,outline=None,width=1): d.polygon(sc(p),fill=fill); 
def line(p,fill,width=3): d.line(sc(p),fill=fill,width=int(width*S),joint="curve")
OUT=(74,44,32)
# wall: picture frame crooked, rug/floor
d.rectangle([0,760*S,W,W],fill=(201,141,96))
for x in range(0,1024,128): line([(x,760),(x-60,1024)],(176,116,78),3)
rr((70,70,330,270),10,(255,250,235),OUT,6); ell((120,105,280,235),(250,205,110),OUT,4); poly([(120,235),(200,150),(280,235)],(94,150,140))
# crooked frame right
poly([(720,80),(940,55),(955,245),(735,275)],(255,250,235)); line([(720,80),(940,55),(955,245),(735,275),(720,80)],OUT,6)
ell((790,110,885,205),(240,160,90),OUT,4)
# sofa back + arms + base (teal)
rr((85,330,939,760),55,(43,122,128),OUT,8)
rr((120,365,430,620),45,(58,140,145),OUT,6)
rr((594,365,904,620),45,(58,140,145),OUT,6)
# center back cushion torn / burst behind dog
rr((405,350,619,630),40,(35,105,112),OUT,6)
# seat cushions left/right intact-ish, center exploded dark cavity
rr((130,600,430,760),35,(66,155,158),OUT,7)
rr((594,600,894,760),35,(66,155,158),OUT,7)
poly([(420,600),(604,600),(640,760),(384,760)],(28,72,78))
line([(420,600),(604,600),(640,760),(384,760),(420,600)],OUT,7)
# arms front
rr((55,520,205,825),55,(38,112,119),OUT,8)
rr((819,520,969,825),55,(38,112,119),OUT,8)
rr((120,735,904,855),35,(35,105,112),OUT,8)
for x in (180,844): rr((x,850,x+55,925),12,(110,70,45),OUT,5)
# torn fabric flaps around center cavity
flaps=[[(420,600),(330,540),(455,520),(500,610)],[(604,600),(700,535),(575,515),(530,615)],[(395,700),(300,760),(430,785),(470,720)],[(630,700),(730,765),(600,790),(560,720)],[(512,585),(455,455),(512,520),(570,450)]]
for f in flaps: poly(f,(82,175,176)); line(f+[f[0]],OUT,6)
# stitch dashes on flaps
for a,b in [((420,600),(455,520)),((604,600),(575,515)),((395,700),(430,785)),((630,700),(600,790))]:
    for t in [i/6 for i in range(6)]:
        x1=a[0]+(b[0]-a[0])*t; y1=a[1]+(b[1]-a[1])*t; x2=a[0]+(b[0]-a[0])*(t+.07); y2=a[1]+(b[1]-a[1])*(t+.07)
        line([(x1,y1),(x2,y2)],(255,240,200),4)
# EXPLODED cushion shell: jagged torn halves + burst lines, visible either side of dog
for pts in [[(405,590),(300,520),(345,640),(275,665),(400,720)],[(619,590),(724,520),(679,640),(749,665),(624,720)]]:
    poly(pts,(24,66,72)); line(pts+[pts[0]],OUT,7)
for a,b in [((330,470),(285,410)),((695,470),(740,410)),((270,600),(205,575)),((755,600),(820,575)),((380,430),(350,365)),((645,430),(675,365))]:
    line([a,b],(217,120,62),9)
random.seed(7)
def fluff(cx,cy,r,n=9,alpha=255):
    # scalloped cloud blob: one filled silhouette, no plate-like inner rings
    pts=[]
    bumps=7
    for i in range(bumps*8):
        a=2*math.pi*i/(bumps*8)
        rad=r*(0.90+0.11*math.sin(a*bumps+cx*.13))
        pts.append((cx+math.cos(a)*rad, cy+math.sin(a)*rad*0.68))
    poly(pts,(255,252,244,alpha)); line(pts+[pts[0]],(150,125,105,alpha),3)
    for _ in range(3):
        x=cx+random.uniform(-r*.5,r*.5); y=cy+random.uniform(-r*.25,r*.25)
        d.arc([(x-r*.22)*S,(y-r*.14)*S,(x+r*.22)*S,(y+r*.18)*S],200,340,fill=(205,188,165,alpha),width=int(2.5*S))
# big fluff drifts behind/around dog, on arms, floor, air
for cx,cy,r in [(330,560,95),(695,555,100),(512,500,110),(250,700,80),(780,705,85),(150,545,55),(875,540,60),(300,880,110),(512,905,130),(730,880,115),(180,930,80),(850,935,80)]:
    fluff(cx,cy,r,11)
for cx,cy,r in [(210,300,34),(820,320,40),(650,240,28),(380,215,30),(905,430,34),(115,420,30),(560,150,24),(300,120,22)]:
    fluff(cx,cy,r,7)
# DOG sitting proud center: tail, body, legs
# tail curling right with fluff
line([(625,790),(735,760),(790,800)],(217,151,62),42); line([(625,790),(735,760),(790,800)],OUT,3)
fluff(795,800,42,7)
GOLD=(232,169,76); GOLD2=(201,128,48); CREAM=(255,232,190)
# haunches
ell((325,640,525,880),GOLD,OUT,7); ell((499,640,699,880),GOLD,OUT,7)
# body chest
poly([(512,430),(635,520),(665,800),(590,880),(434,880),(359,800),(389,520)],GOLD); line([(389,520),(359,800),(434,880),(590,880),(665,800),(635,520)],OUT,7)
# cream chest bib proud
poly([(512,520),(575,600),(560,800),(512,855),(464,800),(449,600)],CREAM)
for yy in range(610,800,42): line([(475,yy),(512,yy+24),(549,yy)],(232,196,150),5)
# front legs straight, paws planted on fluff
rr((438,690,495,885),26,GOLD,OUT,6); rr((529,690,586,885),26,GOLD,OUT,6)
ell((420,855,510,910),CREAM,OUT,6); ell((514,855,604,910),CREAM,OUT,6)
for x in (450,475,545,570): line([(x,875),(x,898)],OUT,4)
# ears floppy
poly([(425,285),(330,325),(320,525),(415,575),(460,430)],GOLD2); line([(425,285),(330,325),(320,525),(415,575)],OUT,7)
poly([(599,285),(694,325),(704,525),(609,575),(564,430)],GOLD2); line([(599,285),(694,325),(704,525),(609,575)],OUT,7)
# head big
ell((368,215,656,545),GOLD,OUT,8)
# forehead tuft
poly([(455,250),(485,205),(520,238),(555,208),(575,258),(450,262)],GOLD); line([(455,250),(485,205),(520,238),(555,208),(575,258)],OUT,5)
# muzzle cream, chin up smug smile
ell((445,400,579,530),CREAM,OUT,6)
ell((478,405,546,455),(58,38,34),OUT,4); ell((492,412,518,430),(255,255,255))
line([(512,452),(512,480)],OUT,5)
# smug closed-ish side-glance eyes: raised brows, half lids, pupils looking left away
for cx in (465,559):
    ell((cx-34,330,cx+34,385),(255,255,255),OUT,5)
    ell((cx-24,342,cx+4,375),(58,38,34))  # pupil shifted left = looking away
    ell((cx-18,346,cx-6,358),(255,255,255))
    # heavy upper lid
    d.pieslice([(cx-36)*S,322*S,(cx+36)*S,392*S],180,360,fill=GOLD,outline=OUT,width=int(5*S))
    line([(cx-38,318),(cx+36,306)],OUT,7)  # raised brow
# smirk
d.arc([462*S,455*S,565*S,535*S],15,150,fill=OUT,width=int(6*S))
line([(552,492),(575,478)],OUT,6)
# cheek blush / freckles
ell((420,420,465,450),(244,170,120,160)); ell((560,420,605,450),(244,170,120,160))
# fluff on head, ear, nose, chest — evidence
fluff(512,205,42,8); fluff(380,470,36,7); fluff(640,455,34,7); fluff(512,610,30,6)
fluff(470,430,20,5)
# foreground fluff drifts over paws/floor + floating bits
for cx,cy,r in [(360,900,75),(660,905,80),(512,945,90),(240,820,55),(790,825,58)]:
    fluff(cx,cy,r,10)
# torn cushion chunks on floor, white innards spilling
for pts in [[(150,845),(300,810),(345,885),(235,935),(145,915)],[(874,845),(724,810),(679,885),(789,935),(879,915)]]:
    poly(pts,(52,138,144)); line(pts+[pts[0]],OUT,7)
fluff(255,870,58,8); fluff(770,870,58,8)
random.seed(21)
for i in range(70):
    x,y=random.uniform(40,984),random.uniform(90,960); r=random.uniform(5,15)
    ell((x-r,y-r*.7,x+r,y+r*.7),(255,252,244,235))
img=img.resize((1024,1024),Image.LANCZOS)
img.save("entry.png",optimize=True)
print("saved")
