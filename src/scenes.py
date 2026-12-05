import json, math
import lib
from lib import *
from chars import *
D=json.load(open('starts.json'));ST=D['starts'];TOT=D['T']
ST2=ST+[TOT+1]
def ph(i,T): return T-ST[i]
SHOTS=[(0,1),(1,6),(6,9),(9,13),(13,18),(18,20),(20,22),(22,25),(25,27),(27,28),(28,30)]
def shot_of(T):
    for k,(a,b) in enumerate(SHOTS):
        if ST[a]<=T<(ST[b] if b<30 else TOT+1): return k
    return len(SHOTS)-1
def setcam(c0,c1,u,T,kicks=()):
    e=ease(u)
    lib.cam.cx=c0[0]+(c1[0]-c0[0])*e;lib.cam.cy=c0[1]+(c1[1]-c0[1])*e;lib.cam.z=c0[2]+(c1[2]-c0[2])*e
    lib.cam.sx=lib.cam.sy=0
    for t0,amp in kicks:
        d=T-t0
        if 0<=d<0.5:
            lib.cam.sx+=amp*math.exp(-d*8)*math.sin(d*60);lib.cam.sy+=amp*.6*math.exp(-d*8)*math.cos(d*55)
SEA=(70,150,210)
def sea(y=1150,T=0):
    rect(-300,y,1500,2300,SEA,ol=False)
    for i in range(7):
        yy=y+60+i*70
        for j in range(5):
            xx=(j*260+i*90+T*30*(1 if i%2 else -1))%1500-200
            arc(xx,yy,60,12,200,340,(220,240,255),5)
def s0(T,u):
    sky((255,236,200),(255,204,160));setcam((540,1000,1.0),(540,960,1.22),u,T)
    cloud(220+T*12,420);cloud(860-T*8,560,.8)
    rect(-300,1240,1500,2300,(150,206,110),ol=False);hills(1240,(120,190,100),50)
    t=T
    flag(120,1260,420,'uk',t);flag(790,1260,420,'us',t)
    garden(300,780,1330,2,t)
    pig(520,1390,1.35,'eat',t)
    ell(690,1362,34,24,(220,170,100))
def s1(T,u):
    sky((170,220,250),(255,244,210));setcam((540,1000,.86),(540,1090,1.12),u,T)
    cloud(180+T*8,330);cloud(840-T*6,470,.9);sea(1120,T)
    isl=pop((T-ST[1])/0.5)
    ell(540,1250,470*isl,170*isl,(240,214,150));ell(540,1210,430*isl,150*isl,(120,190,100))
    if isl>.9:
        for k in range(10):
            yy=1100+k*34
            if k%2==0: line((540,yy),(540,yy+20),(255,255,255),8)
        a2=ph(2,T)
        if a2>0:
            for i,xx in enumerate((470,610)):
                q=pop((a2-0.1*i)/.4);blit(spr('?',140,(255,230,90)),xx,1020-abs(math.sin(a2*5+i))*30,q)
        if T>=ST[3]-.1:
            flag(300,1230,300,'uk',T)
            flag(780,1230,300,'us',T)
        if ph(4,T)>0:
            sheep(250,1290,.8,T);sheep(380,1320,.7,T+1)
        if ph(5,T)>0:
            q=pop(ph(5,T)/.5);garden(660,880,1290,2,T,.7*q)
def s2(T,u):
    sky((190,226,255),(255,246,214))
    kb=ST[8]+0.75;setcam((540,1100,1.0),(560,1120,1.28),u,T,((kb,22),))
    cloud(220+T*10,400);rect(-300,1230,1500,2300,(150,206,110),ol=False);hills(1230,(120,190,100),40)
    garden(120,960,1390,2,T,1.1)
    t=T;bang=T>=kb
    walk=ease((T-ST[6])/0.9)
    fx=-160+walk*400
    lost=T>=ST[7]
    if not bang: pig(700,1500,1.2,'eat',t)
    else: pig(700,1500,1.2,'dead',T-kb)
    skin=(236,120,100) if lost else SKIN
    pr=person(fx,1500,1.15,(110,170,90),'farmer','shock' if T<ST[7] else 'angry',aL=22,aR=(70 if lost else 24),t=t,skin=skin,look=1,blink=(int(T*3)%7==0),ml=abs(math.sin(T*10)))
    if lost:
        hx,hy=pr['hands'][1]
        capsule(hx-150,hy+20,hx+190,hy-30,16,(80,70,76));capsule(hx-150,hy+20,hx-40,hy+6,26,(150,100,60))
        k=(T*3)%1
        for i in (-1,1): circ(pr['head'][0]+i*90+k*10,pr['head'][1]-110-k*50,18*(1-k),(235,235,235),ol=False)
    if bang:
        d=T-kb
        if d<.5:
            hx,hy=pr['hands'][1];r=60+d*420
            if d<.12: circ(hx+260,hy-40,r,(255,250,230),ol=False)
            circ(hx+210+d*160,hy-60-d*120,50+d*220,(235,235,235),ol=False)
            blit(spr('BANG!',150,(255,120,60)),hx+120,hy-260,pop(d/.15))
def s3(T,u):
    sky((200,226,255),(255,236,200));setcam((540,1100,1.02),(540,1090,1.2),u,T)
    rect(-300,1230,1500,2300,(150,206,110),ol=False);hills(1230,(120,190,100),40)
    garden(60,520,1500,2,T,1.0)
    pig(540,1520,1.0,'dead',T+10)
    t=T
    px=1030-ease((T-ST[9])/.7)*210
    person(px,1600,1.1,(150,96,64),'top','angry' if T>=ST[10] else 'flat',aL=24,aR=(110 if ST[9]<=T<ST[10] else 28),t=t)
    person(210,1600,1.1,(110,170,90),'farmer','frown' if T<ST[11] else 'angry',aL=22,aR=(24 if T<ST[11] else 20),t=t,look=1)
    if ST[10]<=T<ST[11]:
        q=pop((T-ST[10])/.3);bubble(780,1130,spr('$',150,(255,230,90)),150,110,830,1260,q*(1+.05*math.sin(T*12)))
    if ST[11]<=T<ST[12]:
        q=pop((T-ST[11])/.25);bubble(330,1130,spr('NO!',130,(255,90,80)),170,110,260,1290,q)
    if T>=ST[12]:
        q=pop((T-ST[12])/.3);x=780+math.sin(T*18)*6
        bubble(x,1120,spr('CUFFS',70,(255,255,255)),170,100,830,1260,q)
        sweat(260,1300,T);sweat(160,1330,T+.4)
def s4(T,u):
    sky((200,226,255),(255,244,214));setcam((540,1000,.92),(540,1040,1.06),u,T,((ST[15]+.7,14),))
    cloud(260,360);cloud(820,460,.8)
    rect(-300,1180,1500,2300,(150,206,110),ol=False)
    rect(-300,1090,1500,1180,SEA,ol=False)
    garden(360,720,1330,2,T,.75)
    tent(160,1250,.8);tent(300,1250,.7)
    nus=0 if T<ST[14] else (6 if T<ST[16] else 12)
    if T>=ST[13]:
        k=pop((T-ST[13])/.4)
        person(150,1290,.7*k,BLUE,'kepi','open',aL=20,aR=140,t=T,ml=abs(math.sin(T*14)))
        if T<ST[14]+0.2:
            for i in range(3): blit(spr('♪',90,(255,230,90)),230+i*50,1050-((T*40+i*30)%100),1)
    if T>=ST[14]:
        for i in range(nus):
            r,c=divmod(i,6);person(110+c*55+(r%2)*25,1400+r*46,.36,BLUE,'kepi','smile',aL=18,aR=18,t=T,bob=abs(math.sin(T*6+i))*4)
        blit(spr('60',130,(255,255,255)),300,1120,pop((T-ST[14])/.3)*(1 if T<ST[16] else .0))
    if T>=ST[15]:
        d=ease((T-ST[15])/1.0);ship(1200-d*330,1110,.7,T,'uk')
        if T>ST[15]+.7 and T<ST[15]+1.1: circ(760,1030,70*((T-ST[15]-.7)/.4+.2),(235,235,235),ol=False)
    if T>=ST[17]:
        for j,(sx,sy) in enumerate(((1250,1130),(1320,1070))):
            d=ease((T-ST[17]-j*.2)/.9);ship(sx-d*(sx-(900-j*40)),sy,.6,T+j,'uk')
    if T>=ST[16]:
        k=ease((T-ST[16])/.6)
        for i in range(6):
            if k>.5: person(500+i*45,1440+(i%2)*40,.34,BLUE,'kepi','smile',aL=18,aR=18,t=T,bob=abs(math.sin(T*6+i))*4)
def s5(T,u):
    sky((255,226,180),(255,196,150))
    setcam((540,1250,1.05),(540,1340,1.9),u,T)
    rect(-400,1180,1600,2400,(170,190,100),ol=False)
    garden(430,690,1500,1,T,.8)
    ell(540,1448,28,20,(220,170,100))
    for i in range(7):
        r,c2=divmod(i,4);person(60+c2*70+r*32,1460+r*44,.46,BLUE,'kepi','flat',aL=20,aR=26,t=T,look=1,blink=False)
    for i in range(7):
        r,c2=divmod(i,4);person(1020-c2*70-r*32,1460+r*44,.46,RED,'bear','flat',aL=20,aR=26,t=T,look=-1)
    if T>=ST[19]:
        for i,(x,y) in enumerate(((150,1230),(900,1230),(280,1260),(790,1270))): sweat(x,y,T+i*.3,1.2)
        vignette(.5*clamp((T-ST[19])/1.2))
def s6(T,u):
    sky((200,226,255),(255,240,210));setcam((540,1050,1.0),(540,1080,1.14),u,T)
    sea(1120,T);rect(-300,1500,1500,2300,(110,90,70),ol=False);rect(-300,1500,1500,1520,(90,70,60),ol=False)
    cloud(200,420)
    ship(820,1480,.9,T,'uk')
    ad=person(500,1700,1.25,(36,44,92),'bicorne','frown',aL=18,aR=(40 if T>=ST[20] else 110),t=T,look=1)
    if T<ST[20]+1.2:
        hx,hy=ad['hands'][1];capsule(hx,hy,hx+110,hy-150*(1-ease((T-ST[20])/1.0)),20,(180,150,60))
    if ST[20]+.4<=T<ST[21]:
        q=pop((T-ST[20]-.4)/.4);bubble(420,1140,spr('NO WAR',70,(255,255,255)),210,110,470,1280,q)
    if T>=ST[21]:
        x=1250-ease((T-ST[21])/1.4)*480
        person(x,1700,1.25,BLUE,'kepi','smile',aL=(60+math.sin(T*6)*10),aR=(60-math.sin(T*6)*10),t=T,beard=True)
def s7(T,u):
    sky((255,226,190),(255,204,160));setcam((540,1030,.98),(540,1060,1.1),u,T)
    cloud(220+T*8,360);rect(-300,1230,1500,2300,(150,206,110),ol=False);hills(1230,(120,190,100),50)
    pts=[(-20,640),(270,760),(540,700),(810,760),(1100,640)]
    if T>=ST[24]:
        for a,b in zip(pts,pts[1:]): line(a,b,(110,80,70),6)
        for i in range(14):
            q=i/14;x=-20+q*1120;y=640+math.sin(q*math.pi*3)*60+(q if q<.5 else 1-q)*160
            poly([(x-22,y),(x+22,y),(x,y+54)],[(230,80,80),(250,210,70),(70,140,210)][i%3])
    tent(130,1290,.9);tent(940,1290,.9,(250,220,200))
    line((540,1320),(540,820),(110,70,50),9);flag(540,1320,500,'uk',T)
    person(400,1560,1.1,(36,44,92),'bicorne','smile',aL=20,aR=(60 if ST[22]<=T else 24),t=T);person(680,1560,1.1,BLUE,'kepi','smile',aL=(60 if ST[22]<=T else 24),aR=20,t=T,beard=True)
    if T>=ST[22]:
        q=pop((T-ST[22])/.4)
        flag(420,1220,220*q,'us',T)
    if ST[23]<=T<ST[24]:
        k=int((T-ST[23])*5)%12+1;rect(400,1020,680,1250,(255,255,255));rect(400,1020,680,1090,(220,60,60))
        blit(spr(str(min(12,k)),130,(60,40,80),6),540,1170,1);blit(spr('12 YEARS',64,(255,255,255)),540,960,pop((T-ST[23])/.3))
    for i in range(5):
        for side,col,hat in((0,BLUE,'kepi'),(1,RED,'bear')):
            x=(200+i*70 if side==0 else 880-i*70);person(x,1730+(i%2)*40,.5,col,hat,'smile',aL=(80+math.sin(T*8+i)*30 if T>=ST[24] else 20),aR=(80-math.sin(T*8+i)*30 if T>=ST[24] else 20),t=T,bob=(abs(math.sin(T*7+i))*10 if T>=ST[24] else 0))
    if T>=ST[24]:
        rs=np.random.RandomState(4)
        for i in range(60):
            x0=rs.rand()*1080;vy=120+rs.rand()*160;ph0=rs.rand()*3;d=(T-ST[24]+ph0)
            xx=x0+math.sin(d*3+i)*30;yy=(d*vy)%1000+300
            circ(xx,yy,9,[(250,80,100),(250,210,70),(70,200,240),(120,220,120)][i%4],ol=False)
def s8(T,u):
    sky((255,236,214),(255,214,176));kb=ST[25]+1.9;setcam((540,1080,1.0),(540,1080,1.12),u,T,((kb,24),))
    rect(-300,1350,1500,2300,(150,100,80),ol=False)
    rect(120,1440,960,1560,(130,84,60));rect(160,1560,200,1760,(110,70,52));rect(880,1560,920,1760,(110,70,52))
    rect(300,1300,780,1440,(250,244,226))
    for k in range(4): line((340,1330+k*24),(740,1330+k*24),(150,130,130),5)
    drop=ease((T-kb+.25)/.25) if T>kb-.25 else 0
    kz=person(540,1450,1.4,(110,120,150),'kaiser','smile',aL=22,aR=(130 if T<kb else 80),t=T)
    mustache(540,kz['head'][1]+40,1.1)
    hx,hy=kz['hands'][1]
    sy=hy-110+(110*drop if T<kb+.2 else 100*(1-ease((T-kb-.2)/.3)))
    rect(hx-40,sy-100,hx+40,sy-40,(120,80,60));rect(hx-60,sy-40,hx+60,sy,(180,60,60))
    if T>=kb:
        circ(540,1370,50,(110,210,130));line((516,1370),(534,1392),(255,255,255),14);line((534,1392),(570,1345),(255,255,255),14)
        d=T-kb
        if d<.5:
            for i in range(5): circ(540+(i-2)*60+d*(i-2)*60,1430-d*60,18*(1-d*1.6),(235,235,235),ol=False)
    if T>=ST[26]:
        q=ease((T-ST[26])/1.2);ix=120+q*(900-120)
        ell(ix,1220,110,40,(120,190,100))
        flag(ix,1220,170,'us',T)
        blit(spr('→',120,(255,255,255)),540,1110,1)
def s9(T,u):
    sky((255,240,200),(210,235,210));setcam((540,1120,1.18),(540,1100,.98),u,T)
    rect(-300,1420,1500,2300,(150,206,110),ol=False)
    d0=ST[27]
    for r,y in enumerate((1560,1700)):
        for i in range(5 if r==0 else 6):
            x=130+i*(170 if r==0 else 150)+(0 if r else 60);col,hat=((BLUE,'kepi'),(RED,'bear'))[(i+r)%2]
            person(x,y,.66,col,hat,'grin' if T>d0 else 'smile',aL=(90+math.sin(T*8+i)*25),aR=(24),t=T,bob=abs(math.sin(T*5+i))*6,ml=abs(math.sin(T*9+i)))
    q=pop((T-d0-1.0)/.35)
    if q>0:
        circ(540,1090,150*q,(255,255,255));blit(spr('0',230,(90,200,120)),540,1085,q*.7);blit(spr('HURT',70,(90,200,120)),540,1200,q)
        for k in range(6): sparkle(540+math.cos(T*2+k)*230,1090+math.sin(T*2+k)*200,24*q)
def s10(T,u):
    t2=ST[29]
    sky((60,40,90),(20,16,40));setcam((540,1010,1.0),(540,1030,1.1),u,T)
    for i in range(30):
        rs=np.random.RandomState(i);x=rs.rand()*1080;y=rs.rand()*1100;r=2+rs.rand()*4
        circ(x,y,r*(0.6+.4*math.sin(T*3+i)),(255,250,210),ol=False)
    ell(540,1450,430,90,(34,28,60),ol=False)
    sp=ease((T-t2+.1)/.4)
    if sp>0:
        for k in range(5): ell(540,1450,300-k*30,70-k*8,(250-k*8,230-k*6,160-k*10),ol=False)
    rect(400,1360,680,1480,(190,190,200));rect(380,1330,700,1366,(210,210,220))
    if sp>0:
        q=pop((T-t2)/.5);pig(540,1340,1.1*q,'idle',T,1)
        ell(540,970,70*q,18*q,(255,236,120),ol=True)
        for k in(-1,1): poly([(540+k*50*q,1180),(540+k*190*q,1090+math.sin(T*6)*14),(540+k*100*q,1230)],(255,255,255))
        line((650,1230),(650,1190),(60,150,70),6);circ(650,1180,18,(250,120,160))
        blit(spr('THE PIG WAR',110,(255,255,255)),540,1700,pop((T-t2-.3)/.4))
        for k in range(8): sparkle(540+math.cos(T*1.5+k*.8)*260,1150+math.sin(T*1.5+k*.8)*210,20*q)
SC=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10]
def frame(f,buf):
    lib.setim(buf);T=f/30.0;k=shot_of(T);a,b=SHOTS[k];t0=ST[a];t1=ST[b] if b<30 else TOT
    u=clamp((T-t0)/(t1-t0));lib.cam.cx=540;lib.cam.cy=960;lib.cam.z=1.0;lib.cam.sx=lib.cam.sy=0
    SC[k](T,u)
    d=T-t0
    if k>0 and d<5/30: overlay((255,255,255),.55*(1-d/(5/30)))
    return buf
