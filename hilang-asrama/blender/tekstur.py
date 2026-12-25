# Label sabun (jenama rekaan) + corak kain. Jalankan: python tekstur.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, random, math, glob
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in f and 'Sans' in f and 'Mono' not in f and 'Oblique' not in f and 'Italic' not in f]
F=sorted(F,key=lambda f:('DejaVuSans-Bold' not in f and 'LiberationSans-Bold' not in f,f))[0]
def f(s): return ImageFont.truetype(F,s)
im=Image.new('RGB',(800,1100),'#1457b8'); d=ImageDraw.Draw(im)
for y in range(1100):
    k=y/1100; d.line([(0,y),(800,y)],fill=(int(20+10*k),int(110-50*k),int(215-60*k)))
random.seed(4)
for i in range(18):
    a=i/18*2*math.pi; d.polygon([(400,640),(400+900*math.cos(a),640+900*math.sin(a)),(400+900*math.cos(a+.17),640+900*math.sin(a+.17))],fill='#2f8be6')
d.ellipse((130,395,670,935),fill='#ffd21f'); d.ellipse((165,430,635,900),fill='#ffffff')
for i in range(26):
    x,y,r=random.randint(20,780),random.randint(380,1080),random.randint(10,38)
    d.ellipse((x-r,y-r,x+r,y+r),outline='#d8f0ff',width=4)
def c(y,t,s,col,st=None):
    w=d.textlength(t,font=f(s)); d.text((400-w/2,y),t,font=f(s),fill=col,stroke_width=st or 0,stroke_fill='#0c2f73')
c(60,'SABUN',170,'#ffffff',10); c(240,'BASUH BAJU',98,'#ffd21f',8)
c(560,'BERSIH',100,'#1457b8'); c(680,'WANGI',100,'#e23b3b'); c(985,'900 g',72,'#ffffff',5)
im.save(D+'/sabun.png')
# cadar berpetak
im=Image.new('RGB',(1024,1024),'#e9eef2'); o=Image.new('RGBA',(1024,1024),(0,0,0,0)); d=ImageDraw.Draw(o)
for i in range(0,1024,128):
    d.rectangle((i,0,i+54,1024),fill=(70,120,170,105)); d.rectangle((i+84,0,i+92,1024),fill=(200,90,80,130))
o2=o.rotate(90); im=Image.alpha_composite(Image.alpha_composite(im.convert('RGBA'),o),o2).convert('RGB'); im.save(D+'/cadar.png')
