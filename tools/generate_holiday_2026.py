#!/usr/bin/env python3
"""Original, typographic PFarma holiday campaign creatives. No confidential data."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
CARDS=json.loads(r'''[{"slug":"regali_pelle","kind":"feed","palette":"gift","kicker":"NATALE · PFARMA","headline":["UN REGALO","CHE SI PRENDE","CURA."],"body":["Idee dermocosmetiche","da scegliere con consiglio professionale."],"cta":"Scrivici PELLE in DM","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"mani_feste","kind":"feed","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["MANI CURATE","PER LE FESTE"],"body":["Gel o semipermanente?","Scegli in base alle tue esigenze."],"cta":"Scrivici UNGHIE in DM","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"viso_feste","kind":"feed","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["UN MOMENTO","PER IL VISO"],"body":["Pulizia viso e trattamenti:","partiamo dalle esigenze della pelle."],"cta":"Scrivici VISO in DM","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"consulenza_regali","kind":"story","palette":"gift","kicker":"NATALE · PFARMA","headline":["REGALI","SKINCARE?"],"body":["Chiedi un consiglio","prima di scegliere."],"cta":"DM: PELLE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"pelle_freddo","kind":"feed","palette":"skin","kicker":"DERMOCOSMESI","headline":["FREDDO E","PELLE SECCA?"],"body":["Detersione delicata,","idratazione e protezione."],"cta":"Scrivici PELLE in DM","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"sopracciglia_info","kind":"feed","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["SOPRACCIGLIA","SU MISURA"],"body":["Informazioni sul PMU,","senza promozioni non confermate."],"cta":"DM: SOPRACCIGLIA","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"regali_ultimi","kind":"story","palette":"gift","kicker":"NATALE · PFARMA","headline":["IDEE REGALO","DA VALUTARE"],"body":["Consigli dermocosmetici","su esigenze e budget."],"cta":"DM: PELLE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"auguri_natale","kind":"story","palette":"gift","kicker":"PFARMA · LAMEZIA TERME","headline":["BUON","NATALE!"],"body":["Un augurio speciale","dal team PFarma."],"cta":"AUGURI DA PFARMA","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"viso_nuovoanno","kind":"feed","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["NUOVO ANNO,","CURA DEL VISO"],"body":["Informati sui percorsi","estetici personalizzati."],"cta":"DM: VISO","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"mani_capodanno","kind":"story","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["MANI IN","PRIMO PIANO"],"body":["Gel o semipermanente:","scopri le opzioni."],"cta":"DM: UNGHIE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"laser_valutazione","kind":"feed","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["LASER: PRIMA","LA VALUTAZIONE"],"body":["Fototipo, caratteristiche del pelo","e precauzioni contano."],"cta":"DM: LASER","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"auguri_anno","kind":"story","palette":"gift","kicker":"PFARMA · LAMEZIA TERME","headline":["GRAZIE PER","QUEST'ANNO"],"body":["Buon 2027","da tutto il team PFarma."],"cta":"BUON ANNO","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"routine_2027","kind":"feed","palette":"skin","kicker":"DERMOCOSMESI","headline":["UNA ROUTINE","CHE TI SOMIGLIA"],"body":["Pochi gesti mirati,","prodotti scelti con criterio."],"cta":"DM: PELLE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"agenda_beauty","kind":"story","palette":"beauty","kicker":"PFARMA BEAUTY","headline":["IL TUO","MOMENTO BEAUTY"],"body":["Chiedi informazioni","e disponibilità trattamenti."],"cta":"DM: PRENOTA","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"pelle_gennaio","kind":"feed","palette":"skin","kicker":"PFARMA · INVERNO","headline":["PELLE E","BASSE TEMPERATURE"],"body":["Proteggere la barriera cutanea","inizia dalla routine quotidiana."],"cta":"DM: PELLE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"epifania_regali","kind":"story","palette":"gift","kicker":"PFARMA · EPIFANIA","headline":["UN PENSIERO","PER LA BEFANA"],"body":["Idee dermocosmetiche","da scegliere insieme."],"cta":"DM: PELLE","footer":"PFarma · PFarma Beauty · Lamezia Terme"},{"slug":"auguri_epifania","kind":"story","palette":"gift","kicker":"PFARMA · LAMEZIA TERME","headline":["BUONA","EPIFANIA"],"body":["Un augurio dal team","PFarma e PFarma Beauty."],"cta":"A PRESTO!","footer":"PFarma · PFarma Beauty · Lamezia Terme"}]''')
BASE=Path(__file__).resolve().parents[1]/"media"/"holiday-2026-27"
BASE.mkdir(parents=True,exist_ok=True)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PAL={
 "gift":("#142b2e","#f9f2e6","#eac688","#c4ded0"),
 "beauty":("#512b3e","#fff3f0","#f0bfb7","#eee0cf"),
 "skin":("#133948","#f4f4ee","#b4d2cc","#e3d3b6")
}
def f(s,b=False): return ImageFont.truetype(BOLD if b else FONT,s)
def fit(d,lines,width,start,bold=False,minimum=24):
 s=start
 while s>minimum:
  font=f(s,bold)
  if all(d.textbbox((0,0),x,font=font)[2]<=width for x in lines):return font
  s-=2
 return f(minimum,bold)
def create(c):
 story=c["kind"]=="story"
 W,H=1080,(1920 if story else 1350)
 dark,light,accent,soft=PAL[c["palette"]]
 im=Image.new("RGB",(W,H),light);d=ImageDraw.Draw(im)
 top=int(H*.71 if story else H*.70)
 d.rectangle((0,0,W,top),fill=dark)
 d.ellipse((695,-260,1390,455),outline=accent,width=6)
 d.ellipse((-380,top-300,420,top+430),outline=soft,width=4)
 d.ellipse((720,top-410,1300,top+170),outline=accent,width=3)
 for i in range(7):
  d.arc((650+i*24,120+i*17,1150+i*24,630+i*17),195,340,fill=soft,width=2)
 d.text((70,74),"PFARMA",font=f(56,True),fill=light)
 d.text((72,150),"beauty & dermocosmesi",font=f(27),fill=soft)
 d.line((72,209,W-75,209),fill=accent,width=3)
 d.text((72,280 if story else 255),c["kicker"],font=fit(d,[c["kicker"]],W-140,29,True),fill=accent)
 lines=c["headline"]
 font=fit(d,lines,W-155,84 if story else 78,True,36)
 y=395 if story else 346
 for line in lines:
  d.text((70,y),line,font=font,fill=light)
  y+=font.size+27
 y=max(y+100,930 if story else 740)
 bfont=fit(d,c["body"],W-154,43 if story else 38,False,26)
 for line in c["body"]:
  d.text((78,y),line,font=bfont,fill=light)
  y+=bfont.size+24
 cta_y=int(H*.79)
 d.rounded_rectangle((70,cta_y,W-70,cta_y+128),radius=33,fill=dark,outline=accent,width=4)
 cf=fit(d,[c["cta"]],W-190,48 if story else 42,True,25)
 box=d.textbbox((0,0),c["cta"],font=cf)
 d.text(((W-(box[2]-box[0]))/2,cta_y+61-(box[3]-box[1])/2-6),c["cta"],font=cf,fill=light)
 foot=f(23)
 fb=d.textbbox((0,0),c["footer"],font=foot)
 d.text(((W-(fb[2]-fb[0]))/2,H-106),c["footer"],font=foot,fill=dark)
 d.rectangle((0,H-15,W,H),fill=accent)
 out=BASE/(c["slug"]+".jpg")
 im.save(out,quality=91,optimize=True,subsampling=0)
 check=Image.open(out)
 assert check.size==(W,H) and out.stat().st_size<8*1024*1024
 print("RENDERED",out.name,W,H,out.stat().st_size)
for c in CARDS: create(c)
