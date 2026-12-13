"""Render colorful sticker scenes, topic banners and original mascot. Pillow, Noto Emoji (optional developer tool)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math, random, shutil, subprocess, sys
from content import ROOT, load_lessons
P=ROOT/'assets'/'pictures'; B=ROOT/'assets'/'banners'; P.mkdir(exist_ok=True); B.mkdir(exist_ok=True)
for p in P.glob('*.png'):p.unlink()
subprocess.run([sys.executable,str(ROOT/'make_base_pictures.py')],check=True)
base={p.stem:Image.open(p).convert('RGBA') for p in P.glob('*.png')}
# More specific renderings for shapes, calendar and counts; abstract words receive decorative art only.
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font=lambda n:ImageFont.truetype(F,n)
colors=[('#DDF6FF','#72C7E7','#245EA1','#FFE89C'),('#E6F8DF','#8ACB91','#217D67','#FFE8A9'),('#EEE4FF','#B5A1ED','#6544AE','#FFD3E4'),('#FFF0D9','#FFBE78','#B85A37','#E6F5BF'),('#FFE5F1','#F4A4C4','#A63C76','#DDE9FF')]
numwords='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
months='january february march april may june july august september october november december'.split()
shapes='circle square triangle rectangle oval diamond line dot'.split()

def star(d,x,y,r,fill):
    pts=[(x+math.cos(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .45),y+math.sin(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .45)) for i in range(10)]
    d.polygon(pts,fill=fill)

def owl(size=200):
    im=Image.new('RGBA',(240,240));d=ImageDraw.Draw(im)
    d.ellipse((32,191,208,220),fill='#ADC9DF');d.polygon([(49,74),(50,15),(104,45),(136,45),(190,15),(191,74)],fill='#315BB6')
    d.ellipse((32,45,208,206),fill='#315BB6');d.ellipse((54,108,186,204),fill='#85CEF3');d.ellipse((46,60,125,139),fill='white');d.ellipse((115,60,194,139),fill='white')
    for x in (88,152):
        d.ellipse((x-18,83,x+18,119),fill='#173A66');d.ellipse((x-10,86,x-1,95),fill='white')
    d.polygon([(108,119),(132,119),(120,136)],fill='#FFAE43');d.ellipse((65,121,82,131),fill='#FFB2BB');d.ellipse((158,121,175,131),fill='#FFB2BB')
    d.ellipse((48,148,86,196),fill='#244C9A');d.ellipse((154,148,192,196),fill='#244C9A');d.rounded_rectangle((76,157,164,201),radius=6,fill='#FFCF66');d.line((120,163,120,199),fill='#CA8036',width=3)
    d.ellipse((81,196,106,215),fill='#FFAE43');d.ellipse((134,196,159,215),fill='#FFAE43');return im.resize((size,size),Image.Resampling.LANCZOS)

def direct(word, key, index):
    w=word.lower();im=Image.new('RGBA',(300,220));d=ImageDraw.Draw(im);fill='#FF976B';outline='#8452B2'
    if w in numwords:
        n=numwords.index(w)+1
        for i in range(n):
            x=36+(i%5)*57;y=26+(i//5)*55;star(d,x,y,20,['#F4B847','#E77DA8','#59BFD4','#82C86C','#A594E7'][i%5])
        return im
    if w in months or w in ['monday','tuesday','wednesday','thursday','friday','saturday','sunday']:
        d.rounded_rectangle((62,24,238,197),radius=22,fill='white',outline='#A594E7',width=4);d.rounded_rectangle((62,24,238,70),radius=17,fill='#7B6BCB');
        d.text((150,47),'MONTH' if w in months else 'DAY',font=font(19),anchor='mm',fill='white');n=str(months.index(w)+1) if w in months else word[:3].upper();d.text((150,128),n,font=font(55),anchor='mm',fill='#4B4389');return im
    if w in shapes:
        if w=='circle':d.ellipse((68,30,232,194),fill=fill,outline=outline,width=6)
        elif w=='oval':d.ellipse((35,52,265,168),fill=fill,outline=outline,width=6)
        elif w=='square':d.rectangle((70,30,230,190),fill=fill,outline=outline,width=6)
        elif w=='rectangle':d.rectangle((35,60,265,160),fill=fill,outline=outline,width=6)
        elif w=='triangle':d.polygon([(150,22),(45,192),(255,192)],fill=fill,outline=outline,width=6)
        elif w=='diamond':d.polygon([(150,18),(260,110),(150,202),(40,110)],fill=fill,outline=outline,width=6)
        elif w=='line':d.line((45,110,255,110),fill=outline,width=13)
        else:d.ellipse((134,94,166,126),fill=outline)
        return im
    if w in ['up','down','turn left','turn right','go straight']:
        pts=[(150,20),(240,110),(190,110),(190,200),(110,200),(110,110),(60,110)]
        d.polygon(pts,fill='#3B9BCB');return im.rotate({'up':0,'down':180,'turn left':90,'turn right':270,'go straight':0}[w],resample=Image.Resampling.BICUBIC)
    if w in ['big','small','long','short']:
        # Opposite concept is shown muted, with target highlighted.
        if w in ['big','small']:
            d.ellipse((17,45,157,185),fill=fill if w=='big' else '#C9D5E4',outline=outline if w=='big' else '#AABACC',width=5);d.ellipse((190,112,258,180),fill=fill if w=='small' else '#C9D5E4',outline=outline if w=='small' else '#AABACC',width=5)
        else:
            d.rounded_rectangle((25,48,275,88),radius=12,fill=fill if w=='long' else '#C9D5E4');d.rounded_rectangle((25,132,145,172),radius=12,fill=fill if w=='short' else '#C9D5E4')
        return im
    if w in ['in','on','under','behind','near','next to','above','below','between','opposite']:
        if w in ['behind','opposite']:return None
        if w=='between':
            d.rounded_rectangle((35,70,105,190),radius=7,fill='#80B7E7');d.rounded_rectangle((195,70,265,190),radius=7,fill='#80B7E7');x,y=150,125
        else:
            d.rounded_rectangle((85,76,215,157),radius=10,fill='#E4B46C',outline='#9A6732',width=4)
            x,y={'in':(150,115),'on':(150,55),'under':(150,180),'near':(245,164),'next to':(242,115),'above':(150,30),'below':(150,197)}[w]
        d.ellipse((x-18,y-18,x+18,y+18),fill='#F05E77',outline='#B94559',width=3);return im
    if w=='orange' and key=='1-4': pass
    return base.get(f'{key}_{index}')

def scene(g,seed):
    pale,accent,dark,extra=colors[g-1];r=random.Random(seed);im=Image.new('RGBA',(420,292),pale);d=ImageDraw.Draw(im)
    d.rounded_rectangle((6,6,414,286),radius=30,fill=pale,outline='white',width=4)
    d.ellipse((-75,187,250,390),fill=extra);d.ellipse((164,217,505,390),fill=accent)
    d.ellipse((32,21,110,99),fill='white');d.ellipse((48,30,128,86),fill='white');d.ellipse((309,21,371,72),fill='white');d.ellipse((337,33,393,72),fill='white')
    for i in range(10):
        x=r.choice([r.randint(20,94),r.randint(326,400)]);y=r.randint(90,236)
        if i%3==0:star(d,x,y,r.randint(5,12),'#FFFFFF')
        else:d.ellipse((x-3,y-3,x+3,y+3),fill=accent)
    # Themed scenic details around the central illustration, not alternative answers.
    unit=str(seed).split('-')[:2]; topic='-'.join(unit)
    if topic in ('1-3','2-7','3-10','5-3','1-8'):
        for x,y in [(22,190),(385,186),(54,228)]:
            d.rounded_rectangle((x-4,y-35,x+4,y+16),radius=3,fill='#AA8761')
            d.ellipse((x-19,y-55,x+19,y-15),fill='#69BB88');d.ellipse((x-14,y-66,x+14,y-28),fill='#95D49F')
    elif topic in ('1-4','2-3','2-8','2-10','5-9'):
        for x in range(8,420,35):
            for y in range(245,292,24):d.rectangle((x,y,x+17,y+12),fill='#FFF9EE')
        d.arc((14,177,91,242),180,360,fill='#DD9B63',width=5)
    elif topic in ('1-5','3-1','4-2','5-6'):
        for x,y in [(20,183),(365,185)]:
            d.rounded_rectangle((x,y,x+26,y+48),radius=5,fill='#F6CE70');d.line((x+5,y+8,x+20,y+8),fill='white',width=3)
    elif topic in ('4-4','4-7','5-2','4-3'):
        d.rounded_rectangle((4,247,416,280),radius=15,fill='#91A7C3')
        for x in range(15,410,45):d.rounded_rectangle((x,261,x+23,266),radius=2,fill='white')
    elif topic in ('1-9','4-10','5-7','4-5'):
        for x,y in [(30,107),(377,146),(50,198),(357,70)]:star(d,x,y,17,'#FFD369')
    d.ellipse((112,18,309,215),fill='#FFFFFF');d.ellipse((100,213,320,247),fill='#CEDBE8');return im

def place(im, art, box):
    bbox=art.getbbox()
    if bbox is None:return False
    art=art.crop(bbox);scale=min(box[2]/art.width,box[3]/art.height);art=art.resize((max(1,round(art.width*scale)),max(1,round(art.height*scale))),Image.Resampling.LANCZOS)
    # Sticker outline plus soft shadow, preserving colors of the subject.
    a=art.getchannel('A');mask=Image.new('L',(art.width+16,art.height+16));mask.paste(a,(8,8));from PIL import ImageFilter
    outline=mask.filter(ImageFilter.MaxFilter(13));st=Image.new('RGBA',mask.size,'white');st.putalpha(outline);st.alpha_composite(art,(8,8))
    x=box[0]-st.width//2;y=box[1]-st.height//2;im.alpha_composite(st,(x,y));return True

illustrated=[];lessons=load_lessons();mascot=owl(112)
for key,l in lessons.items():
    grade=l['grade']; good=[]
    for i,(en,vi) in enumerate(l['words']):
        art=direct(en,key,i);im=scene(grade,f'{key}-{i}')
        if art is not None and art.getbbox():
            place(im,art,(210,123,222,205));illustrated.append(f'{key}_{i}');good.append(art)
            im.alpha_composite(mascot,(312,172))
        else:
            # Clearly decorative companion card, not a picture definition.
            im.alpha_composite(owl(190),(115,22));d=ImageDraw.Draw(im);star(d,102,135,22,'#FBBF47');star(d,317,92,18,'#FBBF47');d.rounded_rectangle((100,229,320,266),radius=17,fill='white');d.text((210,247),'WORD CLUB',font=font(17),anchor='mm',fill=colors[grade-1][2])
        im.convert('RGB').save(P/f'{key}_{i}.png',optimize=True)
    banner=scene(grade,key);d=ImageDraw.Draw(banner)
    for j,art in enumerate(good[:3]):place(banner,art,(92+j*116,125,100,108))
    if not good:banner.alpha_composite(owl(156),(132,38))
    else:banner.alpha_composite(owl(90),(166,193))
    banner.convert('RGB').save(B/f'{key}.png',optimize=True)
(ROOT/'illustrated.txt').write_text('\n'.join(illustrated)+'\n')
hero=scene(1,'home');hero.alpha_composite(owl(218),(101,10));d=ImageDraw.Draw(hero);star(d,70,145,26,'#F4B847');star(d,348,112,24,'#F4B847');hero.convert('RGB').save(ROOT/'assets'/'hero.png',optimize=True)
icon=Image.new('RGBA',(512,512),'#DDF6FF');icon.alpha_composite(owl(470),(21,18));icon.save(ROOT/'assets'/'icon.png')
print('Pictures:',len(list(P.glob('*.png'))),'direct illustrations:',len(illustrated),'banners:',len(list(B.glob('*.png'))))
