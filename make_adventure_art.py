"""Vẽ đồ họa bản đồ gốc bằng Pillow; không cần chạy khi sử dụng ứng dụng."""
from PIL import Image, ImageDraw
from pathlib import Path
import random, math
OUT=Path(__file__).parent/'assets'/'adventure'; OUT.mkdir(exist_ok=True)
P=[('#BDEFFF','#7DD1A1','#43A881','#5CA9D8','#F7D88C'),('#FFF0B5','#C6E7A1','#8DBE69','#DDA96A','#F9DEA7'),('#DCD4FF','#C4B1EC','#9887D5','#7D82D1','#F5DCA2'),('#D3EBFF','#B0D5DE','#78ACB8','#578FB5','#FFDAA5'),('#C1E9F0','#8DDDC4','#4BAE9F','#5B9BBF','#F5DF9C')]

def star(d,x,y,r,fill='#FFD65B',outline=None):
    pts=[(x+math.cos(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .45),y+math.sin(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .45)) for i in range(10)]
    d.polygon(pts,fill=fill,outline=outline)
def cloud(d,x,y,s):
    for a,b,r in [(0,10,20),(22,0,28),(48,10,21)]:d.ellipse((x+(a-r)*s,y+(b-r)*s,x+(a+r)*s,y+(b+r)*s),fill='#F9FDFF')
def tree(d,x,y,s,kind=0):
    d.ellipse((x-22*s,y-6*s,x+22*s,y+9*s),fill='#57977C');d.rounded_rectangle((x-5*s,y-45*s,x+5*s,y),radius=max(1,int(4*s)),fill='#9A6548')
    for a,b,r in [(-13,-40,20),(13,-41,20),(0,-61,23)]:d.ellipse((x+(a-r)*s,y+(b-r)*s,x+(a+r)*s,y+(b+r)*s),fill=['#289C71','#4FBF79','#62C998'][kind%3]);
    d.ellipse((x-12*s,y-75*s,x+3*s,y-61*s),fill='#A5E9AA')
def house(d,x,y,s,castle=False):
    d.ellipse((x-49*s,y-8*s,x+49*s,y+9*s),fill='#6DAD93');d.rounded_rectangle((x-34*s,y-55*s,x+34*s,y),radius=max(2,int(5*s)),fill='#FFF1CD',outline='#AC886E',width=max(1,int(2*s)))
    d.polygon([(x-45*s,y-50*s),(x,y-91*s),(x+45*s,y-50*s)],fill='#E67D72',outline='#AB6066')
    d.rounded_rectangle((x-9*s,y-28*s,x+9*s,y),radius=max(2,int(6*s)),fill='#996747');
    for a in [-21,21]:d.rectangle((x+(a-7)*s,y-43*s,x+(a+7)*s,y-29*s),fill='#72CDE5',outline='#FFF9E8',width=max(1,int(2*s)))
    if castle:
        for a in [-40,40]:
            d.rectangle((x+(a-10)*s,y-75*s,x+(a+10)*s,y),fill='#B4A4E4',outline='#796EB1');d.polygon([(x+(a-17)*s,y-73*s),(x+a*s,y-101*s),(x+(a+17)*s,y-73*s)],fill='#7368BE')
        d.line((x,y-90*s,x,y-125*s),fill='#8C687A',width=max(1,int(3*s)));d.polygon([(x,y-125*s),(x+27*s,y-118*s),(x,y-110*s)],fill='#FFB84C')
def rocket(d,x,y,s):
    d.ellipse((x-25*s,y-4*s,x+25*s,y+8*s),fill='#5D9CA7');d.polygon([(x-13*s,y-13*s),(x-29*s,y),(x-22*s,y-35*s),(x-13*s,y-48*s)],fill='#E56C74');d.polygon([(x+13*s,y-13*s),(x+29*s,y),(x+22*s,y-35*s),(x+13*s,y-48*s)],fill='#E56C74');d.ellipse((x-18*s,y-82*s,x+18*s,y-5*s),fill='#FFF4D7',outline='#52849D',width=max(1,int(2*s)));d.ellipse((x-9*s,y-55*s,x+9*s,y-37*s),fill='#62B8E7',outline='#4C829F',width=max(1,int(2*s)));d.polygon([(x-10*s,y-5*s),(x+10*s,y-5*s),(x,y+21*s)],fill='#F9AC4C')
def owl(d,x,y,s):
    def e(a,b,c,f,fill):d.ellipse((x+a*s,y+b*s,x+c*s,y+f*s),fill=fill)
    d.ellipse((x-56*s,y+44*s,x+56*s,y+57*s),fill='#619D9E');d.polygon([(x-44*s,y-22*s),(x-47*s,y-64*s),(x-10*s,y-42*s),(x+10*s,y-42*s),(x+47*s,y-64*s),(x+44*s,y-22*s)],fill='#324F9D');e(-56,-45,56,53,'#355CB1');e(-39,5,39,49,'#83D7EE');e(-49,-36,2,17,'#FFFFFF');e(-2,-36,49,17,'#FFFFFF');
    for a in [-24,24]:e(a-13,-22,a+13,5,'#183354');e(a-9,-20,a-2,-13,'white')
    d.polygon([(x-9*s,y+9*s),(x+9*s,y+9*s),(x,y+22*s)],fill='#FFB243');e(-42,9,-30,16,'#FFB1C4');e(30,9,42,16,'#FFB1C4');e(-34,42,-10,57,'#FFA83E');e(10,42,34,57,'#FFA83E');d.rounded_rectangle((x-39*s,y+23*s,x+39*s,y+43*s),radius=max(1,int(4*s)),fill='#FFCF68');d.line((x,y+24*s,x,y+43*s),fill='#BC8840',width=max(1,int(2*s)))
def chest(d,x,y,s):
    d.ellipse((x-78*s,y+31*s,x+78*s,y+49*s),fill='#82B69D');d.rounded_rectangle((x-68*s,y-33*s,x+68*s,y+38*s),radius=max(2,int(10*s)),fill='#B86B3E',outline='#704C35',width=max(2,int(3*s)));d.rounded_rectangle((x-70*s,y-62*s,x+70*s,y-10*s),radius=max(3,int(18*s)),fill='#D78A4A',outline='#704C35',width=max(2,int(3*s)))
    for a in [-47,47]:d.rounded_rectangle((x+(a-7)*s,y-55*s,x+(a+7)*s,y+33*s),radius=max(1,int(3*s)),fill='#FFD469');d.line((x+(a-3)*s,y-53*s,x+(a-3)*s,y+30*s),fill='#FFF0AB',width=max(1,int(2*s)))
    d.rounded_rectangle((x-15*s,y-20*s,x+15*s,y+9*s),radius=max(1,int(5*s)),fill='#FFE18A',outline='#AA7837');d.ellipse((x-4*s,y-14*s,x+4*s,y-6*s),fill='#715037');d.rectangle((x-2*s,y-8*s,x+2*s,y+2*s),fill='#715037')
def scenery(g,hero=False):
    w,h=800,400;sky,hill,ground,accent,path=P[g-1];im=Image.new('RGB',(w,h),sky);d=ImageDraw.Draw(im);r=random.Random(g)
    d.ellipse((635,26,712,103),fill='#FFF2A5');cloud(d,105,63,1.4);cloud(d,460,42,.85)
    for x in range(-120,850,185):d.ellipse((x,100+r.randint(-15,25),x+300,420),fill=hill)
    d.polygon([(0,255),(140,205),(280,252),(430,204),(610,232),(800,180),(800,400),(0,400)],fill=ground)
    # A meandering path, river and five distinct destinations.
    d.line([(355,420),(330,355),(420,306),(510,278),(510,240),(592,207)],fill='#BFAD78',width=66,joint='curve');d.line([(355,420),(330,355),(420,306),(510,278),(510,240),(592,207)],fill=path,width=53,joint='curve')
    if g==1:
        for j,c in enumerate(['#E77987','#F7B75D','#FFE480','#80D6A0','#7CCBEB','#9C99D9']):d.arc((120+j*9,-5+j*9,490-j*9,345-j*9),180,360,fill=c,width=10)
        d.ellipse((560,260,799,390),fill='#6CCBE3');d.ellipse((582,275,779,375),fill='#8EDCED')
    if g==2:
        house(d,190,245,1.1);house(d,605,249,.9)
    elif g==3:house(d,588,245,1.25,True)
    elif g==4:
        for j in range(4):
            x=510+j*58;y=220;hh=100+(j%3)*32;d.rounded_rectangle((x,y-hh,x+48,y),radius=6,fill=['#EFAC8B','#86BDD8','#EBD282'][j%3]);
            for k in range(3):d.rectangle((x+10,y-hh+12+k*23,x+21,y-hh+24+k*23),fill='#F7F7DA');d.rectangle((x+29,y-hh+12+k*23,x+40,y-hh+24+k*23),fill='#F7F7DA')
    elif g==5:rocket(d,611,245,1.35);d.ellipse((106,121,240,255),fill='#66BCD9');d.ellipse((132,138,187,191),fill='#6ACB8A');d.ellipse((163,195,220,235),fill='#6ACB8A')
    for x,y,s in [(65,295,1.25),(145,350,.9),(735,255,1.05),(704,360,1.15),(280,245,.75)]:tree(d,x,y,s,g)
    for i in range(34):
        x=r.randint(0,w);y=r.randint(260,h);d.ellipse((x,y,x+6,y+4),fill='#E6F6BA')
    if hero:
        owl(d,370,235,2.0);chest(d,580,322,.95)
        for x,y,s in [(260,80,20),(510,120,17),(635,70,13),(90,180,11)]:star(d,x,y,s)
    else:
        owl(d,350,300,1.1);chest(d,570,340,.63)
    return im

def tile(g,parity):
    w,h=600,240;sky,hill,ground,accent,path=P[g-1];im=Image.new('RGB',(w,h),hill);d=ImageDraw.Draw(im)
    for x,y,r in [(-35,80,140),(550,135,155),(290,230,120)]:d.ellipse((x-r,y-r,x+r,y+r),fill=ground)
    # Curved continuous S-road from center to center; each tile alternates.
    sign=1 if parity==0 else -1; pts=[]
    for y in range(h+1):pts.append((300+sign*195*math.sin(math.pi*y/h),y))
    d.line(pts,fill='#BFA977',width=58);d.line(pts,fill=path,width=46)
    for j in range(10,h,27):
        x=300+sign*195*math.sin(math.pi*j/h);d.ellipse((x-3,j-3,x+3,j+3),fill='#FFF8E3')
    for x,y,s in [(37,60,.55),(561,212,.60),(52,219,.65),(550,60,.55)]:tree(d,x,y,s,g)
    r=random.Random(g*2+parity)
    for i in range(20):
        x=r.randint(10,w-10);y=r.randint(5,h-5)
        if abs(x-(300+sign*195*math.sin(math.pi*y/h)))>45:d.ellipse((x,y,x+5,y+3),fill='#F9F7BD')
    return im

def reward(name):
    im=Image.new('RGB',(640,360),'#E3F7FB');d=ImageDraw.Draw(im);d.ellipse((95,18,545,342),fill='#C8EAF2');d.ellipse((156,36,484,324),fill='#FFF6D6')
    for i in range(12):
        a=i*math.tau/12;star(d,320+math.cos(a)*235,180+math.sin(a)*133,8+(i%3)*4, ['#F9C34D','#8DD8BD','#B0A0E5'][i%3])
    if name=='chest':chest(d,320,203,1.6)
    elif name=='celebrate':owl(d,320,184,1.9)
    else:
        d.polygon([(245,50),(320,111),(395,50),(375,160),(265,160)],fill='#4789C9');d.ellipse((235,109,405,279),fill='#D5A149');d.ellipse((245,119,395,269),fill='#FFE08A');d.ellipse((260,134,380,254),fill='#F5BE4E');star(d,320,194,45,'#FFF4C2')
    return im

scenery(1,True).save(OUT/'hero.png')
for g in range(1,6):
    scenery(g).save(OUT/f'world_{g}.png')
    for parity in range(2):tile(g,parity).save(OUT/f'tile_{g}_{parity}.png')
for name in ['chest','celebrate','medal']:reward(name).save(OUT/f'{name}.png')
for i,c in enumerate(['#65B9A2','#8E9BDB','#EDAA62','#E0B446'],1):
    im=Image.new('RGBA',(160,160));d=ImageDraw.Draw(im);d.polygon([(48,94),(38,154),(79,132),(119,154),(110,94)],fill=c);d.ellipse((11,7,149,145),fill='#C69845');d.ellipse((17,13,143,139),fill='#FFF3BB');d.ellipse((26,22,134,130),fill=c)
    if i==3:chest(d,80,82,.55)
    else:star(d,80,76,41 if i==4 else 33,'#FFF6D3')
    im.save(OUT/f'badge_{i}.png')
