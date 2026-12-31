"""Four architectural film plates in the original 16:9 gate, on landscape A4.
Run at the project root using a Python with fontTools, reportlab, pypdf and Pillow.
An optional, independent print step. It never writes into the film or the stills.
Use --proof for a light set of proofs. Use --publish to embed the original
16-bit sRGB image data with no recompression. Page numbers are one-based.
"""
from pathlib import Path
from math import cos,sin,pi,radians
import argparse,io,csv,struct,os,hashlib,zlib
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape,A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image,ImageCms
from fontTools.ttLib import TTFont as Face
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from pypdf import PdfReader,PdfWriter
from pypdf.generic import (DictionaryObject,NumberObject,NameObject,ArrayObject,DecodedStreamObject)

R=Path(__file__).resolve().parents[2]
D=R/'delivery'
DEST=D/'Review'/'FourRooms.pdf'
tmp=R/'tmp'/'pdfs'
U=72/25.4
W,H=landscape(A4)
CYCLE=[
('S01',130,'五塔夕照','THE FIVE SPIRES',67.,'#95522f'),
('S07',133,'穹顶下的藏卷','THE JEDI ARCHIVES',22.7805,'#43607d'),
('S10',92,'最后一课','THE LAST LESSON',22.7103,'#8a532f'),
('S17',71,'十二席','THE COUNCIL CHAMBER',11.793,'#793935')]
NUM=('I','II','III','IV')
HEAD='塔影将暮'
MARK='TEMPLE AT DUSK'
# Outline conversion for a tiny, document-only embedded Chinese font.
# Convert the original simplified Chinese face without renumbering CFF glyphs.
def lettering():
 src=Path(os.environ.get('TEMPLE_SONG','/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'))
 face=Face(src,fontNumber=2,lazy=True)
 gs=face.getGlyphSet()
 units=face['head'].unitsPerEm
 cm=face.getBestCmap()
 codes=sorted({ord(c) for c in HEAD+' '.join(q[2] for q in CYCLE)})
 codemap={n:cm[n] for n in codes}
 chars=['.notdef']+list(dict.fromkeys(codemap.values()))
 target=FontBuilder(units,isTTF=True)
 target.setupGlyphOrder(chars)
 target.setupCharacterMap(codemap)
 parts={}
 for name in chars:
  contour=TTGlyphPen(None)
  gs[name].draw(Cu2QuPen(contour,.45,reverse_direction=True))
  parts[name]=contour.glyph()
 target.setupGlyf(parts)
 target.setupHorizontalMetrics({name:face['hmtx'][name] for name in chars})
 target.setupHorizontalHeader(ascent=880,descent=-120)
 target.setupNameTable(dict(familyName='Dusk Impressions',styleName='Regular',fullName='Dusk Impressions',psName='DuskImpressions-Regular',copyright=face['name'].getDebugName(0),licenseDescription=face['name'].getDebugName(13) or 'SIL Open Font License 1.1'))
 target.setupOS2(sTypoAscender=880,sTypoDescender=-120,usWinAscent=1000,usWinDescent=200)
 target.setupPost()
 f=io.BytesIO();target.save(f);f.seek(0)
 pdfmetrics.registerFont(TTFont('Song',f))
 path=Path(os.environ.get('TEMPLE_LATIN','/usr/share/fonts/truetype/liberation'))
 for name,file in (('Roman','Serif-Regular'),('Type','Mono-Regular'),('Sans','Sans-Regular')):
  pdfmetrics.registerFont(TTFont(name,str(path/('Liberation'+file+'.ttf'))))

def emblem(p,idx,x,y,hue,r=26.5):
 p.saveState();p.translate(x,y);p.scale(r/26.5,r/26.5)
 p.setStrokeColor(HexColor(hue));p.setFillColor(HexColor(hue));p.setLineCap(1);p.setLineJoin(1)
 def line(w,*a):
  p.setLineWidth(w)
  p.line(*a)
 def ring(rad,w=.53,x=0,y=0):
  p.setLineWidth(w);p.circle(x,y,rad)
 def dot(x,y,r):p.circle(x,y,r,stroke=0,fill=1)
 def contour(v,w=.6,closed=True,fill=False):
  a=p.beginPath();a.moveTo(*v[0])
  for t in v[1:]:a.lineTo(*t)
  if closed:a.close()
  p.setLineWidth(w);p.drawPath(a,stroke=int(w>0),fill=int(fill))
 def poly(n,rad,theta=0):
  return [(rad*cos(radians(theta+360*t/n)),rad*sin(radians(theta+360*t/n))) for t in range(n)]
 ring(25,.53)
 # Four marks take their geometry from a plan, a gimbal, an exercise ring
 # and a twelve-part compass. No silhouettes of performers in the lettering.
 for a in range(4):
  p.rotate(90);dot(0,23,0.73)
 if idx==0:
  for x,z in [(16,.49),(14.55,.35),(11.05,.8)]:
   p.setLineWidth(z);p.rect(-x,-x,2*x,2*x)
  for a in range(4):
   p.rotate(90)
   contour([(-3.8,11.05),(-3.8,12.5),(-2.8,12.5),(-2.8,14.55),(2.8,14.55),(2.8,12.5),(3.8,12.5),(3.8,11.05)],.48,False)
   ring(2.7,.6,7.58,7.58);dot(7.58,7.58,1.48)
   line(.42,-3,0,-5.2,0)
  ring(4.52,.76);contour(poly(8,3.19,22.5),.42);dot(0,0,1.93)
 if idx==1:
  ring(19.7,.73);ring(18.4,.31)
  p.rotate(-30)
  p.setLineWidth(.69);p.ellipse(-7.9,-19.66,7.9,19.66)
  p.rotate(90)
  p.setLineWidth(.55);p.ellipse(-5.52,-19.69,5.52,19.69)
  for k in (0,90,180,270):
   p.rotate(90);line(.65,0,17.81,0,21.77)
  p.rotate(30);ring(3.87,.34);dot(0,0,2.53)
  for a,b,r0 in [(-9,8,.82),(10,-7,.91),(10,1,.55),(-13,-7,.62),(3,14,.63)]:dot(a,b,r0)
 if idx==2:
  ring(19.62,.79);ring(17.72,.38);ring(7.73,.36)
  for k in range(6):
   p.rotate(60)
   p.setLineWidth(.69);p.arc(-16.46,-16.46,16.46,16.46,67,46)
   contour([(0,12.9),(-1.32,15.49),(0,17),(1.32,15.49)],.44,True,True)
   line(.47,0,6.35,0,11.48)
   dot(0,19.67,.91)
  ring(4.19,.68);ring(2.047,.42)
 if idx==3:
  ring(20.32,.82);ring(18.48,.36);ring(14.07,.47);ring(4.28,.42);dot(0,0,2.95)
  p.rotate(15)
  for k in range(12):
   p.rotate(30);contour([(0,16.44),(-1.32,7.06),(0,4.92),(1.32,7.06)],.48)
   contour([(0,16.44),(-1.32,7.06),(0,4.92)],0,True,True)
   line(.38,0,18.48,0,20.32)
   p.rotate(15);line(.51,0,6.78,0,11.81);dot(0,12.7,.53);p.rotate(-15)
 p.restoreState()

def label(p,x,y,t,name,pt,tracking,color,anchor='left'):
 length=pdfmetrics.stringWidth(t,name,pt)+tracking*(len(t)-1)
 x=x-{'right':1,'middle':.5,'left':0}[anchor]*length
 text=p.beginText(x,y)
 text.setFont(name,pt);text.setFillColor(HexColor(color));text.setCharSpace(tracking)
 text.textOut(t);text.setCharSpace(0);p.drawText(text)
 return x+length
def tc(index):
 return '%02d:%02d:%02d:%02d'%(index//86400,index//1440%60,index//24%60,index%24)
def captions(p,i,box,version,entry):
 k,f,cn,en,l,hue=CYCLE[i]
 L,B,A,T=box
 right=L+A
 base=B*.505
 ink='#20201e'
 tint='#554f45'
 stamp=tc(int(entry['首帧含'])+f-2)
 if version=='proofA':
  emblem(p,i,L+24,base+1,hue,24.2)
  label(p,L+67,base+2,cn,'Song',21,4,ink)
  label(p,L+67,base-17,en,'Roman',9.5,1.99,hue)
  label(p,right,base+7,HEAD,'Song',12.7,4.16,ink,'right')
  label(p,right,base-14,MARK+'   /   '+NUM[i],'Roman',9.2,1.9,hue,'right')
  label(p,W*.565,base-11,stamp,'Type',8.39,1.01,tint,'middle')
 else:
  label(p,L,base+3,cn,'Song',20.83,4.31,ink)
  label(p,L+.57,base-15.7,en,'Roman',9.16,1.97,hue)
  emblem(p,i,W*.5,base+1.67,hue,24.16)
  x=right
  label(p,x,base+7,HEAD,'Song',13.6,4.18,ink,'right')
  label(p,x,base-13,MARK+'   ·   '+NUM[i],'Roman',9.17,1.51,hue,'right')
  if version=='proofB':
   label(p,W*.5-47,base-1.3,k+'    '+str(f).zfill(3),'Type',8.37,.67,tint,'right')
   label(p,W*.5+47,base-1.3,stamp,'Type',8.37,.67,tint)
def layout(tag,selected):
 a=io.BytesIO()
 p=canvas.Canvas(a,pagesize=(W,H),pdfVersion=(1,7),pageCompression=1,initialFontName='Roman',invariant=False)
 p.setTitle('塔影将暮   /   Temple at Dusk')
 p.setAuthor('Temple at Dusk')
 p.setCreator('Architectural film plates')
 p.setSubject('科洛桑绝地圣殿  ·  四处光影')
 with (D/'Documentation/Ledger/Shots.csv').open(encoding='utf-8-sig',newline='') as tab:
  log={r['镜号']:r for r in csv.DictReader(tab)}
 for j,i in enumerate(selected):
  k,f,cn,en,mm,hue=CYCLE[i]
  source=D/'Stills'/f'{k}_{f:04}.png'
  l=14.3*U
  w=W-2*l
  h=w*9/16
  b=H-l-h
  p.bookmarkPage(k)
  p.addOutlineEntry(NUM[i]+'  '+cn+'   /   '+tc(int(log[k]['首帧含'])+f-2),k)
  if tag=='print':
   # Placeholders are replaced by the intact IDAT streams, exactly one per page.
   picture=Image.new('RGB',(16,9),(64+i,45,12))
  else:
   with Image.open(source) as im:
    im.thumbnail((1440,810),Image.Resampling.LANCZOS)
    picture=im.convert('RGB')
  p.drawImage(ImageReader(picture),l,b,w,h,mask=None)
  captions(p,i,(l,b,w,h),tag,log[k])
  p.showPage()
 p.save()
 return a.getvalue()

def original(source):
 # PNG adaptive row filters have the same representation as PDF predictor 15.
 # The colour declaration has to match the actual orientation and bit depth.
 data=source.read_bytes()
 assert data.startswith(b'\x89PNG\r\n\x1a\n')
 offset=8;raw=[];intent=None
 while offset<len(data):
  n,k=struct.unpack_from('>I4s',data,offset)
  value=data[offset+8:offset+8+n]
  check,=struct.unpack_from('>I',data,offset+8+n)
  assert zlib.crc32(k+value)==check
  if k==b'IHDR':assert struct.unpack('>IIBBBBB',value)==(3840,2160,16,2,0,0,0)
  if k==b'IDAT':raw.append(value)
  if k==b'sRGB':intent=value
  offset+=n+12
 assert len(raw)>0 and intent is not None
 return b''.join(raw)
def press(body,destination):
 artist=PdfReader(io.BytesIO(body))
 writer=PdfWriter(clone_from=artist)
 N=NameObject;I=NumberObject
 rgb=DecodedStreamObject()
 rgb.set_data(ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
 rgb[N('/N')]=I(3);rgb[N('/Alternate')]=N('/DeviceRGB')
 profile=writer._add_object(rgb)
 refs=[]
 for j,(k,f,*_) in enumerate(CYCLE):
  path=D/'Stills'/f'{k}_{f:04}.png'
  data=original(path)
  refs.append(hashlib.sha256(data).hexdigest())
  table=writer.pages[j]['/Resources']['/XObject']
  one,=list(table.keys())
  obj=table[one]
  assert int(obj['/Width'])==16
  obj._data=data
  for name,value in {'/Width':I(3840),'/Height':I(2160),'/BitsPerComponent':I(16),'/ColorSpace':ArrayObject([N('/ICCBased'),profile]),'/Filter':N('/FlateDecode'),
    '/DecodeParms':DictionaryObject({N('/Colors'):I(3),N('/Columns'):I(3840),N('/BitsPerComponent'):I(16),N('/Predictor'):I(15)})}.items():
   obj[N(name)]=value
 credits=(D/'Documentation/Credits.md').read_bytes()
 writer.add_attachment('Credits.md',credits)
 writer.write(destination)
 confirm=PdfReader(destination)
 assert len(confirm.pages)==4 and confirm.attachments['Credits.md'][0]==credits
 for j,p in enumerate(confirm.pages):
  obj,=list(p['/Resources']['/XObject'].values())
  body=obj.get_object()
  assert hashlib.sha256(body._data).hexdigest()==refs[j]
  assert CYCLE[j][2] in p.extract_text().replace(' ','') and HEAD in p.extract_text().replace(' ','')
  print(CYCLE[j][0],CYCLE[j][1],len(body._data),refs[j][:16])
def main():
 arg=argparse.ArgumentParser(description=__doc__)
 arg.add_argument('--proof',nargs='*',default=[])
 arg.add_argument('--page',type=int,choices=range(1,5))
 arg.add_argument('--publish',action='store_true')
 opt=arg.parse_args()
 tmp.mkdir(exist_ok=True,parents=True)
 lettering()
 chosen=[opt.page-1] if opt.page else range(4)
 if opt.publish:
  assert not opt.page
  src=tmp/DEST.name
  press(layout('print',chosen),src)
  src.replace(DEST)
 else:
  for style in opt.proof or ['A','B','C']:
   assert style in 'ABC'
   target=tmp/('plate'+style+'.pdf')
   target.write_bytes(layout('proof'+style,chosen))
   print(target)
if __name__=='__main__':main()
