"""Author the three illuminated screen prints and plate for the ZV computer."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageStat
import math as m,random,ast
from pathlib import Path
from math import sin,cos,pi
out=Path('site/assets'); source=Path('.impeccable/review/render')
computer=Image.open(source/'computer.png').convert('RGBA')
W,H=computer.size
bounds=computer.getbbox();assert bounds;x0,y0,x1,y1=bounds;assert x0>0 and y0>0 and x1<W and y1<H,computer.getbbox()
print(computer.size,computer.getbbox(),ImageStat.Stat(computer).mean)
shadow=Image.new('RGBA',computer.size); sh=ImageDraw.Draw(shadow)
for x,y,w,h in [(.52,.728,.35,.122),(.324,.86,.285,.065),(.667,.924,.06,.034)]:
 sh.ellipse(((x-w)*W,(y-h)*H,(x+w)*W,(y+h)*H),fill=(0,0,0,218))
shadow=shadow.filter(ImageFilter.GaussianBlur(29));shadow.alpha_composite(computer);shadow.save(out/'machine.webp',quality=91,method=6)
pts=ast.literal_eval(next(l[7:] for l in (source/'final.log').read_text().splitlines() if l.startswith('SCREEN ')))
x,y=pts[0];w=pts[1][0]-x;h=pts[2][1]-y;skew=pts[1][1]-y
print('plate',x,y,w,h,skew)
for mode in ['orbit','lax','bread','ghost','monitor']:
 ink=Image.new('L',(1200,920));d=ImageDraw.Draw(ink);rnd=random.Random(33)
 for i in range(105):
  a=rnd.randrange(102,1098);b=rnd.randrange(109,811);r=rnd.choice([2,3,4]);d.rectangle((a-r,b-r,a+r,b+r),rnd.randrange(76,244))
 for a,b,r in [(185,256,32),(952,137,24),(990,693,41),(290,737,24),(854,305,14),(468,106,18),(147,590,16)]:
  d.polygon([(a,b-r),(a+r*.2,b-r*.2),(a+r,b),(a+r*.2,b+r*.2),(a,b+r),(a-r*.2,b+r*.2),(a-r,b),(a-r*.2,b-r*.2)],255)
 if mode=='orbit':
  # Orthographically projected meridians, tilted rings and an eclipsing moon
  def turn(a,b):return (600+.934*a+.358*b,460-.358*a+.934*b)
  def orbital(r,t):return turn(r*cos(t),r*.246*sin(t))
  def rings(sign):
   for radius,thick in [(491,4),(470,18),(444,6),(410,3)]:
    d.line([orbital(radius,pi*i*sign/200) for i in range(201)],250,thick)
  rings(-1);R=287;d.ellipse((600-R,460-R,600+R,460+R),0,255,10)
  def sphere(u,v):
   a=R*cos(v)*sin(u);b=R*sin(v);z=R*cos(v)*cos(u)
   return turn(a,b*cos(.32)+z*sin(.32)),z*cos(.32)-b*sin(.32)
  for lat in range(-80,90,10):
   p=[sphere(t*pi/360,lat*pi/180) for t in range(-360,361)];d.line([q for q,z in p if z>=0],243,7)
  for lon in range(-165,181,15):
   p=[sphere(lon*pi/180,t*pi/360) for t in range(-180,181)];line=[q for q,z in p if z>=0]
   if len(line)>1:d.line(line,244,7)
  d.line([orbital(463,pi*i/200) for i in range(201)],0,51);rings(1)
  a,b=orbital(470,.845*pi);d.ellipse((a-31,b-31,a+31,b+31),255)
 else:
  d.rounded_rectangle((280,145,920,713),62,0)
  if mode=='bread':
   # Hand-pixelled slice of toast
   rows=['    ########    ','  ############  ',' ##          ## ','##            ##','##            ##',' ##          ## ','  #  ##  ##  #  ','  #  ##  ##  #  ','  #          #  ','  #   #  #   #  ','  #    ##    #  ','  #          #  ','  ############  ']
   for i,row in enumerate(rows):
    for j,c in enumerate(row):
     if c=='#':d.rectangle((400+25*j,166+i*25,424+25*j,190+i*25),255)
  elif mode=='ghost':
   # Landmark-style open hand, an illustration rather than camera output.
   wrist=(609,480)
   paths=[[(489,396),(441,338),(396,308)],[(517,350),(475,221),(458,168)],[(578,326),(575,194),(572,130)],[(645,330),(680,207),(693,158)],[(709,359),(754,261),(773,225)]]
   d.line([wrist]+[p[0] for p in paths]+[wrist],255,12)
   for path in paths:
    d.line(path,255,12)
    for px,py in path:d.ellipse((px-15,py-15,px+15,py+15),255)
  elif mode=='monitor':
   for left,right in [(267,575),(625,933)]:
    d.rounded_rectangle((left,174,right,401),23,outline=255,width=15)
    mid=(left+right)//2
    d.line((mid,401,mid,459),255,13)
    d.line((mid-68,459,mid+68,459),255,13)
    for i,shade in enumerate((84,167,255)):
     d.rectangle((left+39+i*78,247,left+98+i*78,327),shade)
  else:
   # field markings and a ball in motion
   for i in range(3):
    d.line((267+i*60,306+i*60,544,306+i*60),218,14)
   d.ellipse((487,147,838,498),0,255,18)
   d.arc((540,203,790,453),194,274,255,15)
   for i in range(11):d.line((747-i*21,462+i*2,824-i*14,388+i*9),181,6)
  title,size={'bread':('BREADCRUMB',149),'lax':('LAXDB',177),'ghost':('GHOST HAND',145),'monitor':('MONITOR MATCH',120)}[mode]
  f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',size)
  d.text((600,630),title,font=f,anchor='mm',fill=255)
  d.text((600,765),'[ VIEW PROJECT ]',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',46),anchor='mm',fill=230)
 bloom=ink.filter(ImageFilter.GaussianBlur(10));a=ImageChops.add(ink.point(lambda t:t*.82),bloom.point(lambda t:t*.78))
 a=ImageChops.add(a,ink.filter(ImageFilter.GaussianBlur(32)).point(lambda t:t*.54))
 for i in range(0,920,9):ImageDraw.Draw(a).line((0,i,1200,i),0,1)
 screen=Image.new('RGBA',a.size,(255,102,26,0));screen.putalpha(a)
 sw,sh=round(W*w),round(H*(h+skew));plate=screen.transform((sw,sh),Image.Transform.AFFINE,(1200/sw,0,0,-920*skew/h/sw,920/(H*h),0),Image.Resampling.BICUBIC)
 plate.putalpha(plate.getchannel("A").point([round(p/17)*17 for p in range(256)]))
 plate.save(out/(mode+'.webp'),quality=90,method=6)
 preview=shadow.copy();preview.alpha_composite(plate,(round(x*W),round(y*H)));bg=Image.new('RGB',(W,H),(23,22,21));bg.paste(preview,mask=preview.getchannel('A'));bg.resize((600,528),Image.Resampling.LANCZOS).save(source/(mode+'.png'))
print('screen position in %',x*100,y*100,sw/W*100,sh/H*100)
