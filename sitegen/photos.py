"""Photo prep: crops, blurs, WebP export. Sources in ../raw (old site) and ../graw (Google)."""
from PIL import Image, ImageFilter, ImageDraw, ImageOps
from pathlib import Path
R=Path('/workspace/mcalpindental'); O=R/'sitegen'/'img'; O.mkdir(exist_ok=True)
def save(im,name,maxw,q=80):
    im=im.convert('RGB')
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    im.save(O/f'{name}.webp','WEBP',quality=q,method=6); print(name,im.size)
def fblur(im,box,r=26,feather=18):
    x0,y0,x1,y1=box; bl=im.filter(ImageFilter.GaussianBlur(r))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle(box,radius=12,fill=255); m=m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(bl,im,m)
# Dr portraits
im=ImageOps.exif_transpose(Image.open(R/'raw/Dr.-McAlpin-pic.jpeg')); w,h=im.size
save(im.crop((0,int(h*.02),w,int(h*.02)+int(w*1.25))),'dr-ryan-portrait',1300)
im=ImageOps.exif_transpose(Image.open(R/'raw/Dr.-Mcalpin-say-cheese.jpeg')); w,h=im.size
save(im.crop((0,0,w,min(h,int(w*1.15)))),'dr-ryan-smile',1200)
save(Image.open(R/'graw/g03.jpg'),'team-standing',2000)
save(Image.open(R/'graw/g01.jpg'),'team-seated',2000)
lob=Image.open(R/'graw/g02.jpg'); save(lob,'suite-107-lobby',1170,84)
# blueprint line drawing of the same lobby photo
import cv2,numpy as np
a=cv2.GaussianBlur(np.array(lob.convert('L')),(0,0),1.4); e=cv2.Canny(a,28,80); e=cv2.dilate(e,np.ones((2,2),np.uint8))
g=Image.fromarray(e)
bp=Image.new('RGB',lob.size,(12,30,60)); d=ImageDraw.Draw(bp)
for x in range(0,lob.width,40): d.line([(x,0),(x,lob.height)],fill=(22,48,88),width=1)
for y in range(0,lob.height,40): d.line([(0,y),(lob.width,y)],fill=(22,48,88),width=1)
bp.paste(Image.new('RGB',lob.size,(191,224,211)),(0,0),g)
save(bp,'suite-107-lobby-lines',1170,82)
# Kingsley on the Hill sign: blur other tenants, keep McAlpin Dental panel
s=Image.open(R/'graw/g04.jpg'); ox,oy=300,600
for b in [(268,122,508,228),(268,226,508,276),(268,274,508,318),(268,364,508,410),(268,408,508,460),(262,548,512,596),(-5,505,135,580)]:
    s=fblur(fblur(s,(b[0]+ox,b[1]+oy,b[2]+ox,b[3]+oy),r=40,feather=8),(b[0]+ox,b[1]+oy,b[2]+ox,b[3]+oy),r=40,feather=8)
s.crop((0,560,2000,1500)).save(R/'sign_check.jpg',quality=85)
save(s,'kingsley-sign',2000)
