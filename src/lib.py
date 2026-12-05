import cv2, numpy as np, math, glob, json
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
OL=(62,24,70)
im=None
class Cam: cx=540;cy=960;z=1.0;sx=0;sy=0
cam=Cam()
def setim(a):
    global im; im=a
def S(x,y): return (int(round((x-cam.cx)*cam.z+540+cam.sx)),int(round((y-cam.cy)*cam.z+960+cam.sy)))
def L(v): return max(1,int(round(v*cam.z)))
def ow(): return max(2,int(round(5*cam.z)))
AA=cv2.LINE_AA
def ell(x,y,rx,ry,col,ang=0,ol=True):
    c=S(x,y);a=(L(rx),L(ry))
    cv2.ellipse(im,c,a,ang,0,360,col,-1,AA)
    if ol: cv2.ellipse(im,c,a,ang,0,360,OL,ow(),AA)
def circ(x,y,r,col,ol=True):
    c=S(x,y)
    cv2.circle(im,c,L(r),col,-1,AA)
    if ol: cv2.circle(im,c,L(r),OL,ow(),AA)
def poly(pts,col,ol=True):
    p=np.array([S(*q) for q in pts],np.int32)
    cv2.fillPoly(im,[p],col,AA)
    if ol: cv2.polylines(im,[p],True,OL,ow(),AA)
def rect(x0,y0,x1,y1,col,ol=True): poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],col,ol)
def line(p,q,col,w): cv2.line(im,S(*p),S(*q),col,L(w),AA)
def capsule(x0,y0,x1,y1,w,col,ol=True):
    if ol:
        r=w/2+ow()/max(cam.z,.01)
        cv2.line(im,S(x0,y0),S(x1,y1),OL,L(2*r),AA)
        cv2.circle(im,S(x0,y0),L(r),OL,-1,AA);cv2.circle(im,S(x1,y1),L(r),OL,-1,AA)
    cv2.line(im,S(x0,y0),S(x1,y1),col,L(w),AA)
    cv2.circle(im,S(x0,y0),L(w/2),col,-1,AA);cv2.circle(im,S(x1,y1),L(w/2),col,-1,AA)
def arc(x,y,rx,ry,a0,a1,col,w): cv2.ellipse(im,S(x,y),(L(rx),L(ry)),0,a0,a1,col,L(w),AA)
def clamp(u,a=0,b=1): return max(a,min(b,u))
def ease(u):
    u=clamp(u);return u*u*(3-2*u)
def back(u):
    u=clamp(u);c=1.70158;return 1+(c+1)*(u-1)**3+c*(u-1)**2
def pop(u): return back(u) if u>0 else 0
_fonts={}
def font(sz,black=True):
    k=(sz,black)
    if k not in _fonts:
        p=glob.glob('/usr/share/fonts/truetype/google-fonts/**/ArchivoBlack*.ttf',recursive=True) or ['/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf']
        _fonts[k]=ImageFont.truetype(p[0],sz)
    return _fonts[k]
_spr={}
def spr(text,size=120,col=(255,255,255),sw=8):
    k=(text,size,col,sw)
    if k in _spr:return _spr[k]
    f=font(size);bb=f.getbbox(text);w=bb[2]-bb[0]+4*sw;h=bb[3]-bb[1]+4*sw
    img=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(img)
    d.text((2*sw-bb[0],2*sw-bb[1]),text,font=f,fill=col+(255,),stroke_width=sw,stroke_fill=OL+(255,))
    _spr[k]=np.array(img);return _spr[k]
def blit(s,x,y,sc=1.0,a=1.0,world=True,rot=0):
    if a<=0 or sc<=0:return
    if world: sx,sy=S(x,y);k=sc*cam.z
    else: sx,sy=int(x),int(y);k=sc
    h,w=s.shape[:2];nw,nh=int(w*k),int(h*k)
    if nw<2 or nh<2:return
    r=cv2.resize(s,(nw,nh),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
    x0=sx-nw//2;y0=sy-nh//2;x1=x0+nw;y1=y0+nh
    cx0,cy0=max(x0,0),max(y0,0);cx1,cy1=min(x1,W),min(y1,H)
    if cx1<=cx0 or cy1<=cy0:return
    r=r[cy0-y0:cy1-y0,cx0-x0:cx1-x0]
    al=(r[...,3:4].astype(np.float32)/255)*a
    roi=im[cy0:cy1,cx0:cx1].astype(np.float32)
    im[cy0:cy1,cx0:cx1]=(roi*(1-al)+r[...,:3]*al).astype(np.uint8)
_grad={}
def sky(top,bot):
    k=(top,bot)
    if k not in _grad:
        t=np.linspace(0,1,H)[:,None,None]
        _grad[k]=(np.array(top)[None,None,:]*(1-t)+np.array(bot)[None,None,:]*t).astype(np.uint8).repeat(W,1)
    im[:]=_grad[k]
def overlay(col,a):
    if a<=0:return
    im[:]=(im.astype(np.float32)*(1-a)+np.array(col,np.float32)*a).astype(np.uint8)
_vig=None
def vignette(a):
    global _vig
    if _vig is None:
        yy,xx=np.mgrid[0:H,0:W];d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)
        _vig=np.clip((d-0.5)/0.9,0,1).astype(np.float32)[...,None]
    im[:]=(im.astype(np.float32)*(1-a*_vig)).astype(np.uint8)
