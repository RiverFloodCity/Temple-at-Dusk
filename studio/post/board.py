"""Contact sheets for render review. Only uses outputs from the project."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import glob,math
P=argparse.ArgumentParser()
P.add_argument('patterns',nargs='+')
P.add_argument('-w',type=int,default=540)
P.add_argument('-c',type=int,default=2)
P.add_argument('-o',default='work/preview/board.jpg')
P.add_argument('-n',type=int,default=1)
P.add_argument('--clip',nargs=4,type=int)
P.add_argument('--plain',action='store_true')
P.add_argument('--square',action='store_true',help='Fit the whole frame in square cells, preserving aspect')
a=P.parse_args()
items=[p for arg in a.patterns for p in sorted(glob.glob(arg))][::a.n]
W=a.w;cols=min(a.c,len(items));rows=math.ceil(len(items)/cols)
if a.clip:
 x,y,w,h=a.clip;H=round(W*h/w)
else:H=W if a.square else round(W*9/16)
k=0 if a.plain else 22
canvas=Image.new('RGB',(W*cols,(H+k)*rows),(12,16,18))
d=ImageDraw.Draw(canvas);ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for i,path in enumerate(items):
 im=Image.open(path)
 if a.clip:im=im.crop((x,y,x+w,y+h))
 if a.square:im.thumbnail((W,H),Image.Resampling.LANCZOS)
 else:im=im.resize((W,H),Image.Resampling.LANCZOS)
 X=i%cols*W;Y=i//cols*(H+k)
 canvas.paste(im,(X+(W-im.width)//2,Y+(H-im.height)//2))
 if not a.plain:d.text((X+8,Y+H+3),str(path.split('/')[-1]),fill='#dcc6a5',font=ft)
canvas.save(a.o,quality=93,subsampling=0)
