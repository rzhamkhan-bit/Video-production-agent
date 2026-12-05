import lib
from lib import *
SKIN=(250,205,160);RED=(206,62,62);BLUE=(62,104,196);GREEN=(104,176,92);CREAM=(250,240,215);GOLD=(240,190,60)
def person(x,y,s=1.0,col=BLUE,hat=None,expr='smile',aL=20,aR=20,t=0,look=0,skin=SKIN,beard=False,blink=False,bob=0,ml=0):
    u=s;y=y-bob
    capsule(x-34*u,y-70*u,x-34*u,y-6*u,36*u,(70,50,80));capsule(x+34*u,y-70*u,x+34*u,y-6*u,36*u,(70,50,80))
    ell(x-34*u,y-4*u,30*u,14*u,(50,40,60));ell(x+34*u,y-4*u,30*u,14*u,(50,40,60))
    ell(x,y-170*u,72*u,112*u,col)
    hands=[]
    for sd,a in((-1,aL),(1,aR)):
        sx_,sy_=x+sd*64*u,y-235*u;r=math.radians(a);ex=sx_+sd*math.sin(r)*105*u;ey=sy_+math.cos(r)*105*u
        capsule(sx_,sy_,ex,ey,30*u,col);circ(ex,ey,17*u,skin);hands.append((ex,ey))
    hy=y-335*u
    circ(x,hy,72*u,skin)
    if beard: poly([(x-60*u,hy+10*u),(x+60*u,hy+10*u),(x+46*u,hy+80*u),(x,hy+112*u),(x-46*u,hy+80*u)],(245,245,245))
    ey_=hy-6*u
    for sd in(-1,1):
        ex=x+sd*27*u
        if blink: line((ex-11*u,ey_),(ex+11*u,ey_),OL,5*u)
        else:
            r=15*u if expr=='shock' else 12*u
            circ(ex,ey_,r,(255,255,255),ol=False);circ(ex+look*5*u,ey_,r*0.5,OL,ol=False)
    if expr=='angry':
        line((x-42*u,hy-30*u),(x-12*u,hy-18*u),OL,6*u);line((x+42*u,hy-30*u),(x+12*u,hy-18*u),OL,6*u)
    my=hy+32*u
    if expr in('smile','happy'): arc(x,my-8*u,22*u,14*u,10,170,OL,5*u)
    elif expr in('frown','angry'): arc(x,my+8*u,22*u,12*u,190,350,OL,5*u)
    elif expr=='flat': line((x-16*u,my),(x+16*u,my),OL,5*u)
    elif expr in('open','shock'):
        ell(x,my,16*u,(12+ml*10)*u,(120,30,50));
    elif expr=='grin':
        ell(x,my-2*u,26*u,(12+8*ml)*u,(120,30,50),ol=True);rect(x-20*u,my-12*u,x+20*u,my-4*u,(255,255,255),ol=False)
    if hat:
        if hat=='farmer':
            ell(x,hy-52*u,108*u,20*u,(236,208,110));ell(x,hy-72*u,60*u,44*u,(236,208,110));rect(x-60*u,hy-62*u,x+60*u,hy-48*u,(170,70,60))
        elif hat=='bear':
            rect(x-52*u,hy-170*u,x+52*u,hy-30*u,(40,34,48));ell(x,hy-170*u,52*u,16*u,(40,34,48));circ(x+30*u,hy-178*u,12*u,RED)
        elif hat=='kepi':
            ell(x,hy-52*u,70*u,40*u,(40,66,140));ell(x+34*u,hy-34*u,50*u,12*u,(30,40,80));rect(x-70*u,hy-52*u,x+70*u,hy-38*u,(40,66,140))
        elif hat=='bicorne':
            poly([(x-100*u,hy-36*u),(x-60*u,hy-92*u),(x+60*u,hy-92*u),(x+100*u,hy-36*u),(x,hy-58*u)],(36,44,92));circ(x,hy-76*u,9*u,GOLD)
        elif hat=='kaiser':
            ell(x,hy-48*u,72*u,50*u,(150,150,168));rect(x-72*u,hy-48*u,x+72*u,hy-30*u,(120,120,140));poly([(x-8*u,hy-92*u),(x+8*u,hy-92*u),(x,hy-150*u)],GOLD)
        elif hat=='top':
            rect(x-52*u,hy-150*u,x+52*u,hy-40*u,(50,40,50));ell(x,hy-40*u,86*u,14*u,(50,40,50));rect(x-52*u,hy-64*u,x+52*u,hy-48*u,RED)
    return {'hands':hands,'head':(x,hy)}
def mustache(x,y,s):
    poly([(x,y),(x-70*s,y-20*s),(x-90*s,y+6*s),(x-34*s,y+10*s)],(70,50,40));poly([(x,y),(x+70*s,y-20*s),(x+90*s,y+6*s),(x+34*s,y+10*s)],(70,50,40))
def pig(x,y,s=1.0,state='eat',t=0,flip=1):
    u=s;body=(248,172,188);f=flip
    if state=='dead':
        for dx in(-70,-25,25,70): capsule(x+dx*u,y-120*u,x+dx*1.15*u,y-205*u,24*u,body)
        ell(x,y-70*u,125*u,78*u,body)
        hx,hy=x+f*135*u,y-60*u
        poly([(hx-10*u*f,hy-50*u),(hx+14*u*f,hy-100*u),(hx+36*u*f,hy-46*u)],body);circ(hx,hy,56*u,body);ell(hx+f*36*u,hy+8*u,26*u,20*u,(240,140,160))
        for k in(-1,1): line((hx-6*u+k*14*u,hy-24*u),(hx+10*u+k*14*u,hy-8*u),OL,5*u);line((hx+10*u+k*14*u,hy-24*u),(hx-6*u+k*14*u,hy-8*u),OL,5*u)
        for k in range(3):
            a=t*5+k*2.1;circ(hx+math.cos(a)*70*u,hy-95*u+math.sin(a)*18*u,10*u,(255,225,80))
        return (hx,hy)
    bob=math.sin(t*9)*10*u if state=='eat' else math.sin(t*3)*4*u
    for dx in(-70,-30,38,78): capsule(x+dx*u,y-60*u,x+dx*u,y-6*u,26*u,body)
    ell(x,y-110*u,125*u,82*u,body)
    poly([(x-f*120*u,y-120*u),(x-f*160*u,y-170*u),(x-f*140*u,y-140*u),(x-f*172*u,y-130*u)],body,ol=False)
    hx,hy=x+f*125*u,y-130*u+(abs(bob)*1.0+20*u if state=='eat' else bob)
    poly([(hx-12*u*f,hy-48*u),(hx+12*u*f,hy-104*u),(hx+36*u*f,hy-44*u)],body);circ(hx,hy,58*u,body)
    ell(hx+f*40*u,hy+10*u,28*u,22*u,(240,140,160));circ(hx+f*34*u,hy+10*u,4*u,OL,ol=False);circ(hx+f*52*u,hy+10*u,4*u,OL,ol=False)
    circ(hx+f*6*u,hy-14*u,6*u,OL,ol=False)
    return (hx,hy)
def sheep(x,y,s=1.0,t=0):
    u=s;b=math.sin(t*4)*5*u
    for dx in(-34,34): capsule(x+dx*u,y-40*u,x+dx*u,y-4*u,14*u,(70,60,70))
    for dx,dy in((-40,-70),(0,-86),(40,-70),(-10,-56),(26,-54),(-24,-90)): circ(x+dx*u,y+dy*u-b,36*u,(250,250,250))
    ell(x+66*u,y-76*u-b,24*u,28*u,(70,60,70))
def flag(x,y,h,kind,t):
    line((x,y),(x,y-h),(110,70,50),7);circ(x,y-h,8,GOLD,ol=False)
    w=h*0.7;hh=h*0.46
    def P(a,b): return (x+a*w,y-h+8+b*hh+math.sin(t*5+a*4)*7*a)
    if kind=='uk':
        poly([P(0,0),P(1,0),P(1,1),P(0,1)],(52,70,150))
        for p,q in(((0,0),(1,1)),((1,0),(0,1))): line(P(*p),P(*q),(250,250,250),h*0.1)
        line(P(.5,0),P(.5,1),(250,250,250),h*0.14);line(P(0,.5),P(1,.5),(250,250,250),h*0.14)
        line(P(.5,0),P(.5,1),(200,40,50),h*0.07);line(P(0,.5),P(1,.5),(200,40,50),h*0.07)
    else:
        poly([P(0,0),P(1,0),P(1,1),P(0,1)],(250,250,250))
        for k in range(0,7,2): poly([P(0,k/7),P(1,k/7),P(1,(k+1)/7),P(0,(k+1)/7)],(200,40,50),ol=False)
        poly([P(0,0),P(.45,0),P(.45,4/7),P(0,4/7)],(52,70,150),ol=False)
    p=np.array([S(*P(*q)) for q in((0,0),(1,0),(1,1),(0,1))],np.int32);cv2.polylines(lib.im,[p],True,OL,ow(),AA)
def ship(x,y,s=1.0,t=0,fl='uk'):
    u=s;b=math.sin(t*2.2+x*.01)*8*u;y=y+b
    poly([(x-150*u,y-70*u),(x+150*u,y-70*u),(x+110*u,y),(x-110*u,y)],(130,84,60))
    rect(x-150*u,y-84*u,x+150*u,y-70*u,(240,200,100))
    line((x,y-84*u),(x,y-330*u),(90,60,50),9*u)
    poly([(x+8*u,y-320*u),(x+120*u,y-230*u),(x+8*u,y-130*u)],CREAM);poly([(x-8*u,y-300*u),(x-100*u,y-220*u),(x-8*u,y-140*u)],CREAM)
    flag(x,y-330*u,70*u,fl,t)
def tent(x,y,s=1.0,col=CREAM):
    u=s;poly([(x-90*u,y),(x,y-130*u),(x+90*u,y)],col);poly([(x-22*u,y),(x,y-60*u),(x+22*u,y)],(90,60,70))
def garden(x0,x1,y,rows=2,t=0,s=1.0):
    n=int((x1-x0)/(80*s))
    for r in range(rows):
        for i in range(n):
            px=x0+i*80*s+(r%2)*40*s;py=y+r*46*s
            ell(px,py,26*s,10*s,(120,80,58),ol=False)
            for a in(-24,0,24): ell(px+a*s*.5,py-16*s,14*s,24*s,(80,170,80),ang=a)
            if (i+r)%3==0: ell(px+12*s,py-2*s,12*s,9*s,(220,170,100))
def bubble(x,y,sp,w,h,tx,ty,sc=1.0,a=1.0):
    ell(x,y,w*sc,h*sc,(255,255,255));poly([(x-20*sc,y+h*sc*.8),(x+24*sc,y+h*sc*.8),(tx,ty)],(255,255,255));ell(x,y,w*sc-6,h*sc-6,(255,255,255),ol=False)
    blit(sp,x,y,sc*.8)
def cloud(x,y,s=1.0):
    for dx,dy,r in((-60,0,50),(0,-24,64),(66,0,48),(10,12,52)): circ(x+dx*s,y+dy*s,r*s,(255,255,255),ol=False)
def sweat(x,y,t,s=1):
    k=(t*2)%1;circ(x,y+k*40*s,8*s*(1-k*.4),(150,210,250))
def sparkle(x,y,r,col=(255,240,120)):
    poly([(x,y-r),(x+r*.25,y-r*.25),(x+r,y),(x+r*.25,y+r*.25),(x,y+r),(x-r*.25,y+r*.25),(x-r,y),(x-r*.25,y-r*.25)],col,ol=False)
def hills(y,col,amp=60,ph=0):
    pts=[(-200,2200)]
    for i in range(0,16):
        xx=-200+i*120;pts.append((xx,y-amp*math.sin(i*.9+ph)))
    pts.append((1400,2200));poly(pts,col,ol=False)
