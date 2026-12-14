#!/usr/bin/env python3
"""Public-only original PFarma Christmas gift graphics. No stock or price claims."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
CARDS=json.loads(r'''[{"id":"gift_3idee","format":"feed","eyebrow":"GUIDA REGALI · PFARMA","lines":["3 IDEE REGALO","PER CHI AMA","PRENDERSI CURA"],"notes":["Viso • Corpo • Skincare","Ti aiutiamo a scegliere."],"cta":"DM: REGALO","theme":"cream"},{"id":"gift_scelta","format":"story","eyebrow":"NATALE · CONSIGLIO REGALO","lines":["NON SAI","COSA","REGALARE?"],"notes":["Dicci per chi è","e il tuo budget."],"cta":"SCRIVI: REGALO","theme":"wine"},{"id":"gift_rituale","format":"feed","eyebrow":"NATALE · PFARMA","lines":["UN REGALO","CHE DIVENTA","UN RITUALE"],"notes":["Detersione • Idratazione","Cura quotidiana della pelle."],"cta":"DM: REGALO","theme":"green"},{"id":"gift_budget","format":"story","eyebrow":"NATALE · PFARMA","lines":["UN PENSIERO","PER OGNI","BUDGET"],"notes":["Meglio un consiglio","che un acquisto a caso."],"cta":"DM: REGALO","theme":"cream"},{"id":"gift_ultimo","format":"feed","eyebrow":"NATALE · IDEE REGALO","lines":["ANCORA UN","REGALO DA","SCEGLIERE?"],"notes":["Raccontaci gusti e budget.","Verifichiamo le opzioni disponibili."],"cta":"DM: REGALO","theme":"wine"}]''')
BASE=Path(__file__).resolve().parents[1]/"media"/"holiday-2026-27";BASE.mkdir(parents=True,exist_ok=True)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PAL={"cream":("#1c3e3a","#fff5e8","#b38a49","#e0ceaa"),
     "wine":("#542d3c","#fff2eb","#d2a35a","#e9c9b9"),
     "green":("#234034","#fff4e6","#bc9953","#b2d3bb")}
def font(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
def fit(d,lines,maxw,size,b=True):
 while size>=27:
  f=font(size,b)
  if all(d.textbbox((0,0),x,font=f)[2]<=maxw for x in lines):return f
  size-=2
 return font(27,b)
def draw(c):
 story=c["format"]=="story";W,H=1080,(1920 if story else 1350)
 dark,paper,gold,soft=PAL[c["theme"]]
 img=Image.new("RGB",(W,H),paper);d=ImageDraw.Draw(img)
 d.rectangle((0,0,W,int(H*.75)),fill=dark)
 for i in range(6):
  d.arc((W-510+i*27,-390+i*27,W+190+i*27,350+i*27),0,180,fill=gold,width=3)
 d.ellipse((-380,int(H*.63),290,int(H*.90)),outline=soft,width=4)
 # small stylized gift box with looped ribbon, no pretend photographed products
 bx,by=750,240
 d.rounded_rectangle((bx-54,by+10,bx+150,by+145),radius=12,outline=gold,width=7)
 d.rectangle((bx+28,by+10,bx+64,by+145),fill=gold)
 d.line((bx-60,by+12,bx+155,by+12),fill=gold,width=13)
 d.arc((bx-4,by-81,bx+52,by+14),185,355,fill=gold,width=8)
 d.arc((bx+49,by-81,bx+108,by+14),185,355,fill=gold,width=8)
 d.text((70,74),"PFARMA",font=font(55,True),fill=paper)
 d.text((72,148),"beauty & dermocosmesi",font=font(26),fill=soft)
 d.line((70,205,1010,205),fill=gold,width=2)
 d.text((70,282 if story else 258),c["eyebrow"],font=fit(d,[c["eyebrow"]],940,30,True),fill=gold)
 heading=fit(d,c["lines"],935,82 if story else 78)
 y=510 if story else 400
 for line in c["lines"]:
  d.text((65,y),line,font=heading,fill=paper)
  y+=heading.size+26
 y=max(y+100,1040 if story else 785)
 bf=fit(d,c["notes"],930,42 if story else 36,False)
 for line in c["notes"]:
  d.text((75,y),line,font=bf,fill=soft)
  y+=bf.size+24
 cy=int(H*.82)
 d.rounded_rectangle((68,cy,W-68,cy+122),radius=30,fill=paper,outline=gold,width=4)
 cf=fit(d,[c["cta"]],820,48)
 b=d.textbbox((0,0),c["cta"],font=cf)
 d.text(((W-(b[2]-b[0]))/2,cy+61-(b[3]-b[1])/2-5),c["cta"],font=cf,fill=dark)
 foot="Consiglio professionale · PFarma · Lamezia Terme"
 ff=fit(d,[foot],950,27,False)
 bb=d.textbbox((0,0),foot,font=ff)
 d.text(((W-bb[2])/2,H-103),foot,font=ff,fill=dark)
 d.rectangle((0,H-15,W,H),fill=gold)
 path=BASE/(c["id"]+".jpg");img.save(path,quality=91,optimize=True,subsampling=0)
 check=Image.open(path)
 assert check.size==(W,H) and path.stat().st_size>50000
 print("RENDERED",path.name,check.size,path.stat().st_size)
for c in CARDS:draw(c)
