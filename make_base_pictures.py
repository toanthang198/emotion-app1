"""Optional: regenerate illustrations from installed Noto Color Emoji, and original app icon."""
from PIL import Image,ImageDraw,ImageFont
from content import ROOT,load_lessons
from pathlib import Path

# Original owl icon, composed from geometric shapes.
im=Image.new('RGBA',(512,512),(0,0,0,0)); d=ImageDraw.Draw(im)
d.rounded_rectangle((12,12,500,500),radius=104,fill='#E6F1FF')
d.ellipse((87,105,425,426),fill='#2857A6')
d.polygon([(109,183),(115,82),(204,132)],fill='#2857A6');d.polygon([(403,183),(397,82),(308,132)],fill='#2857A6')
d.ellipse((139,151,260,274),fill='white');d.ellipse((252,151,373,274),fill='white')
d.ellipse((179,186,222,229),fill='#132D54');d.ellipse((291,186,334,229),fill='#132D54')
d.polygon([(234,251),(278,251),(256,287)],fill='#F9B54C')
d.rounded_rectangle((135,301,377,417),radius=18,fill='#FFFFFF');d.polygon([(145,311),(256,337),(367,311),(367,392),(256,420),(145,392)],fill='#F9D575');d.line((256,337,256,418),fill='#A9762C',width=6)
im.save(ROOT/'assets'/'icon.png')

symbols={
'cat':'🐈','dog':'🐕','bird':'🐦','fish':'🐟','duck':'🦆','rabbit':'🐇','apple':'🍎','banana':'🍌','orange':'🍊','mango':'🥭','grape':'🍇','pear':'🍐',
'pen':'🖊️','pencil':'✏️','book':'📕','bag':'🎒','ruler':'📏','head':'🙂','hand':'✋','eye':'👁️','ear':'👂','nose':'👃','mouth':'👄',
'mother':'👩','father':'👨','sister':'👧','brother':'👦','grandmother':'👵','grandfather':'👴','ball':'⚽','doll':'🪆','kite':'🪁','robot':'🤖','train':'🚆','car':'🚗','rice':'🍚','bread':'🍞','milk':'🥛','water':'💧','egg':'🥚','cake':'🍰',
'house':'🏠','door':'🚪','window':'🪟','bed':'🛏️','chair':'🪑','shirt':'👔','dress':'👗','hat':'🎩','shoes':'👟','socks':'🧦','run':'🏃','jump':'🤸','swim':'🏊','sing':'🎤','dance':'💃','draw':'✏️',
'library':'📚','teacher':'🧑‍🏫','student':'🧑‍🎓','school':'🏫','read':'📖','write':'✍️','paint':'🎨','cycle':'🚴','cook':'🍳','sunny':'☀️','rainy':'🌧️','cloudy':'☁️','windy':'🌬️','hot':'🥵','cold':'🥶','doctor':'🧑‍⚕️','nurse':'👩‍⚕️','farmer':'🧑‍🌾','driver':'🚕','pilot':'🧑‍✈️','artist':'🧑‍🎨',
'get up':'🛏️','have breakfast':'🥣','go to school':'🏫','have lunch':'🍱','do homework':'📝','go to bed':'🛌','maths':'🔢','science':'🔬','music':'🎵','art':'🎨','park':'🌳','cinema':'🎬','market':'🛒','hospital':'🏥','museum':'🏛️','supermarket':'🛒','bus':'🚌','bicycle':'🚲','motorbike':'🏍️','plane':'✈️','boat':'⛵','taxi':'🚕','happy':'😊','sad':'😢','tired':'😴','hungry':'🍽️','thirsty':'🥤','excited':'🤩','football':'⚽','basketball':'🏀','badminton':'🏸','tennis':'🎾','volleyball':'🏐','swimming':'🏊',
'fever':'🤒','cough':'😷','rest':'🛌','exercise':'🏃','ticket':'🎫','passport':'🛂','suitcase':'🧳','hotel':'🏨','beach':'🏖️','airport':'🛫','mountain':'⛰️','river':'🏞️','forest':'🌲','lake':'🏞️','island':'🏝️','waterfall':'💦','recycle':'♻️','rubbish':'🗑️','computer':'💻','keyboard':'⌨️','screen':'🖥️','phone':'📱','internet':'🌐','message':'✉️'}
# Exclude ambiguous representations; pictures are optional and never the sole cue.
for word in ['doll','driver','nurse','get up','park','market','supermarket','hungry','thirsty','cough','passport','river','lake','waterfall','jump']:
    symbols.pop(word,None)
symbols.update(dict(line.split('|',1) for line in (ROOT/'symbols.txt').read_text(encoding='utf-8').splitlines()))
for w in ['hello','goodbye','plate','pumpkin','cup','arm','grass','cut','plant a tree','running','skate','listen to music','brush my teeth','geography','IT','hair']:
    symbols.pop(w,None)
font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
colors={'red':'#DC2626','blue':'#2563EB','green':'#16A34A','yellow':'#FACC15','pink':'#EC4899','black':'#1E293B','white':'#FFFFFF','purple':'#9333EA','brown':'#92400E','orange':'#F97316','grey':'#9CA3AF'}
nums=['one','two','three','four','five','six','seven','eight','nine','ten']
for key,l in load_lessons().items():
    for i,(en,vi) in enumerate(l['words']):
        word=en.lower(); im=Image.new('RGBA',(300,220),(0,0,0,0)); d=ImageDraw.Draw(im)
        if key=='1-1' and word in colors: d.rounded_rectangle((78,38,222,182),radius=35,fill=colors[word],outline='#CBD5E1',width=3)
        elif word in nums:
            n=nums.index(word)+1
            for j in range(n):
                x=35+(j%5)*48;y=60+(j//5)*65;d.ellipse((x,y,x+38,y+38),fill='#2563EB')
        elif word in ['eraser','table','skirt']:
            if word=='eraser': d.rounded_rectangle((75,70,225,150),radius=15,fill='#F472A3');d.rectangle((143,70,174,150),fill='#E0E7FF')
            elif word=='table':d.rounded_rectangle((46,58,254,90),radius=8,fill='#A16207');d.rectangle((65,90,88,187),fill='#A16207');d.rectangle((211,90,234,187),fill='#A16207')
            else:d.polygon([(105,48),(195,48),(245,179),(55,179)],fill='#C084FC');d.rectangle((105,48,195,65),fill='#7E22CE')
        elif word in symbols:
            tile=Image.new('RGBA',(160,160),(0,0,0,0));td=ImageDraw.Draw(tile);td.text((12,4),symbols[word],font=font,embedded_color=True)
            bbox=tile.getbbox()
            if not bbox:continue
            tile=tile.crop(bbox);tile.thumbnail((180,180));im.alpha_composite(tile,((300-tile.width)//2,(220-tile.height)//2))
        else:continue
        im.save(ROOT/'assets'/'pictures'/f'{key}_{i}.png')
