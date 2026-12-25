import os, struct, zlib, math
W=H=1024
px=bytearray(W*H*3)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def put(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        for x in range(max(0,x0),min(W,x1)): put(x,y,c)
def ell(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry)+1):
        for x in range(int(cx-rx),int(cx+rx)+1):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: put(x,y,c)
def ring(cx,cy,rx,ry,w,c):
    for y in range(int(cy-ry-w),int(cy+ry+w)+1):
        for x in range(int(cx-rx-w),int(cx+rx+w)+1):
            d=((x-cx)/rx)**2+((y-cy)/ry)**2
            if 0.72<=d<=1.18: put(x,y,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(min(ys),max(ys)+1):
        xs=[]
        for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
            if (y0<=y<y1) or (y1<=y<y0): xs.append(x0+(y-y0)*(x1-x0)/(y1-y0))
        xs.sort()
        for a,b in zip(xs[::2],xs[1::2]):
            for x in range(int(a),int(b)+1): put(x,y,c)
def line(x0,y0,x1,y1,w,c):
    n=max(abs(x1-x0),abs(y1-y0),1)
    for i in range(n+1): ell(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,w,w,c)
# room
for y in range(H):
    t=y/H; rect(0,y,W,y+1,(int(214-70*t),int(232-60*t),int(220-40*t)))
rect(0,720,W,H,C('8a5a33'))
for i in range(8): line(0,750+i*36,W,735+i*36,3,C('744a28'))
rect(70,70,430,430,C('fdf6d8')); rect(92,92,408,408,C('bfe3ea'))
line(250,92,250,408,8,C('fdf6d8')); line(92,250,408,250,8,C('fdf6d8'))
ell(160,170,48,48,C('ffd94d')); ell(330,150,70,34,C('ffffff')); ell(370,140,52,30,C('ffffff'))
poly([(92,408),(200,300),(300,408)],C('7fb069')); poly([(230,408),(340,285),(408,408)],C('5d9461'))
# coffee spill first (under cat paws/mug)
ell(760,845,250,72,C('4a2c14')); ell(620,880,150,42,C('5b3719')); ell(905,805,120,38,C('5b3719'))
for x,y,r in [(560,930,20),(980,900,16),(700,950,13),(880,940,22)]: ell(x,y,r,r//2,C('4a2c14'))
# tail
for i in range(81):
    a=math.pi*(0.15+0.95*i/80); ell(205+150*math.cos(a),760-120*math.sin(a),34,34,C('e8862e'))
for i in range(0,81,16):
    a=math.pi*(0.15+0.95*i/80); ell(205+150*math.cos(a),760-120*math.sin(a),20,20,C('b85c14'))
# cat body sitting calmly
ell(430,690,215,235,C('f29b38')); ell(430,735,132,175,C('ffe3bd'))
poly([(300,300),(345,130),(445,245)],C('f29b38')); poly([(560,300),(515,130),(415,245)],C('f29b38'))
poly([(322,272),(348,180),(410,240)],C('ffb3a7')); poly([(538,272),(512,180),(450,240)],C('ffb3a7'))
ell(430,405,205,185,C('f7a844'))
for x in (350,405,460,510): line(x,245,x-12,300,9,C('c96a1b'))
for y in (620,690,760):
    line(255,y,320,y+18,10,C('c96a1b')); line(605,y,540,y+18,10,C('c96a1b'))
# innocent wide eyes glancing away from mug
ell(355,405,52,62,C('ffffff')); ell(505,405,52,62,C('ffffff'))
ell(338,398,27,38,C('2e7d5b')); ell(488,398,27,38,C('2e7d5b'))
ell(338,398,13,24,C('171717')); ell(488,398,13,24,C('171717'))
ell(330,382,8,10,C('ffffff')); ell(480,382,8,10,C('ffffff'))
line(300,325,385,308,8,C('8a4b12')); line(560,325,475,308,8,C('8a4b12'))
poly([(412,472),(448,472),(430,492)],C('e56b7f'))
line(430,492,430,508,5,C('8a4b12')); line(430,508,402,522,5,C('8a4b12')); line(430,508,458,522,5,C('8a4b12'))
ell(300,500,42,24,C('ffb3a7')); ell(560,500,42,24,C('ffb3a7'))
for dy in (-18,0,18):
    line(300,478+dy,165,462+dy*2,4,C('ffffff')); line(560,478+dy,695,462+dy*2,4,C('ffffff'))
# front legs and neat paws, one paw faintly coffee-stained
ell(350,800,58,120,C('f29b38')); ell(510,800,58,120,C('f29b38'))
ell(345,918,78,36,C('ffe3bd')); ell(520,918,78,36,C('ffe3bd'))
ell(548,905,30,16,C('6b3d1a'))
for x in (320,350,380,495,525,555): line(x,900,x,928,4,C('c96a1b'))
# knocked-over mug on its side, mouth facing viewer-left
ring(905,700,62,92,18,C('b91c1c'))
poly([(690,610),(900,585),(925,790),(715,825)],C('dc2626'))
poly([(690,610),(900,585),(910,650),(700,680)],C('f87171'))
ell(700,718,58,112,C('7f1d1d')); ell(700,718,42,92,C('3b1d0d')); ell(688,690,20,42,C('6b3d1a'))
line(735,640,905,620,10,C('ffffff'))
# coffee paw prints leading away
for x,y in [(610,900),(665,935),(735,905)]:
    ell(x,y,17,13,C('3b1d0d'))
    for dx in (-18,-6,6,18): ell(x+dx,y-20,6,8,C('3b1d0d'))
# speech bubble: WHO, ME?
ell(790,300,205,118,C('ffffff')); poly([(640,365),(585,455),(705,390)],C('ffffff'))
FONT={'W':['10001','10001','10001','10101','10101','11011','10001'],'H':['10001','10001','10001','11111','10001','10001','10001'],'O':['01110','10001','10001','10001','10001','10001','01110'],',':['00000','00000','00000','00000','01100','00100','01000'],'M':['10001','11011','10101','10101','10001','10001','10001'],'E':['11111','10000','10000','11110','10000','10000','11111'],'?':['01110','10001','00001','00110','00100','00000','00100'],' ':['00000']*7}
def text(s,x,y,scale,c):
    for ch in s:
        g=FONT[ch]
        for r,row in enumerate(g):
            for col,v in enumerate(row):
                if v=='1': rect(x+col*scale,y+r*scale,x+(col+1)*scale-2,y+(r+1)*scale-2,c)
        x+=6*scale
text('WHO, ME?',625,252,9,C('173f35'))
# write PNG
os.makedirs('/output',exist_ok=True)
raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
def chunk(t,d): return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b'')
open('/output/entry.png','wb').write(png)
print('wrote /output/entry.png',len(png))
