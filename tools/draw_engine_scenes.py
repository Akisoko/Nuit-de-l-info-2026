"""Original hand-inked, side-on stage art. No external assets."""
from pathlib import Path
import random, json, subprocess, math, html
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'public/assets/engine-art'; OUT.mkdir(exist_ok=True)
ctx=json.loads(subprocess.check_output(['php','-r',f'require "{ROOT}/src/MuseumData.php"; echo json_encode(Horizon\\MuseumData::context(), JSON_THROW_ON_ERROR);']))
ink='#302b26'; paper='#e5dbc0'; red='#833c32'; dark='#4d4840'; R=random.Random(2046)
def esc(s): return html.escape(str(s))
def path(d,f='none',s=ink,w=2,extra=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def rect(x,y,w,h,f='none',s=ink,sw=2,extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{s}" stroke-width="{sw}" {extra}/>'
def ellipse(x,y,rx,ry,f='none',s=ink,w=2): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def text(x,y,t,size=16,fill=ink,anchor='middle'): return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" font-family="Georgia,serif" letter-spacing="1">{esc(t)}</text>'
def group(body,x=0,y=0,scale=1):return f'<g transform="translate({x} {y}) scale({scale})">{body}</g>'
def svg(body,w=1200,h=680):
 return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M-2 2L2 -2M0 7L7 0M5 9L9 5" stroke="#302b26" stroke-width=".65" opacity=".55"/></pattern><pattern id="cross" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 0L6 6M6 0L0 6" stroke="#302b26" stroke-width=".5" opacity=".45"/></pattern><pattern id="paper" width="23" height="19" patternUnits="userSpaceOnUse"><path d="M1 4h3m8 9h2m5-9h2m-16 13h2" stroke="#665746" opacity=".18" stroke-width=".7"/></pattern></defs>{body}</svg>'''
def write(name,body,w=1200,h=680): (OUT/(name+'.svg')).write_text(svg(body,w,h))
def scratch(x,y,w,h,n=100,op=.22):
 a=[]
 for _ in range(n):
  xx=x+R.random()*w; yy=y+R.random()*h; ll=R.uniform(2,17)
  a.append(path(f'M{xx:.1f} {yy:.1f}l{ll:.1f} {-ll*.32:.1f}',s=ink,w=R.choice([.5,.7,1]),extra=f'opacity="{op}"'))
 return ''.join(a)
def column(x):
 return group(rect(0,93,29,400,'#b0a58e')+rect(4,100,21,385,'url(#hatch)','none')+path('M-8 80H37V97H-8ZM-4 485H33V503H-4Z','#d4c6a9')+path('M8 106V476M20 106V476',s=ink,w=1),x)
def wall(palette):
 bg, dado=palette
 b=rect(0,0,1200,680,bg,'none')+rect(0,0,1200,680,'url(#paper)','none')
 b+=rect(0,0,1200,66,'#403a33','none')+rect(0,66,1200,16,'#a99b82')+rect(0,83,1200,8,'#ded1b2')
 b+=rect(0,397,1200,113,dado)+rect(0,397,1200,113,'url(#hatch)','none')+path('M0 393H1200M0 399H1200M0 506H1200',s=ink,w=3)
 for i in range(0,1200,120): b+=rect(i+7,411,106,81,'none',ink,1)+rect(i+11,416,98,71,'none',ink,.8)
 b+=rect(0,510,1200,170,'#b6a98e')+rect(0,510,1200,170,'url(#paper)','none')
 for y in [520,549,583,624,672]: b+=path(f'M0 {y}H1200',s=ink,w=1.1)
 for row,(y1,y2) in enumerate(zip([520,549,583,624],[549,583,624,672])):
  for x in range(-60 if row%2 else 0,1200,155): b+=path(f'M{x} {y1}v{y2-y1}',s=ink,w=.8)
 b+=scratch(0,90,1200,300,450,.13)+scratch(0,520,1200,155,230,.3)
 b+=rect(0,646,1200,34,'#302b26','none')+path('M0 646H1200',s='#d7c8a9',w=1)
 return b

def arch(x,y,w,h,label,number='',open_=True):
 # vertical door, a flat silhouette; all elevations have parallel lines.
 d=f'M0 {h}V{w*.46} Q0 0 {w/2} 0 Q{w} 0 {w} {w*.46}V{h}Z'
 b=path(d,'#a99b81',ink,3)
 b+=path(f'M8 {h}V{w*.48} Q8 10 {w/2} 10 Q{w-8} 10 {w-8} {w*.48}V{h}Z','#3b3630',ink,2)
 b+=path(f'M18 {h}V{w*.5}Q18 22 {w/2} 22Q{w-18} 22 {w-18} {w*.5}V{h}Z','#24221f')
 for i in range(3): b+=path(f'M{20+i*6} {h-4}V{w*.52}',s='#746653',w=1)
 b+=rect(-4,h-9,w+8,12,'#8e8067')+rect(3,-34,w-6,23,'#d7c6a6')+text(w/2,-18,label,12 if len(label)>11 else 14)
 if number: b+=text(w/2,43,number,20,'#b4a58c')
 return group(b,x,y)

def frame(x,y,w,h,body):
 a=rect(0,0,w,h,'#7c6d55',ink,3)+rect(5,5,w-10,h-10,'#bca98a',ink,1)+rect(12,12,w-24,h-24,'#e1d3b6',ink,2)+rect(16,16,w-32,h-32,'url(#paper)','none')
 a+=body+path(f'M2 2L12 12M{w-2} 2l-10 10M2 {h-2}l10 -10M{w-2} {h-2}l-10 -10',s=ink,w=1)
 return group(a,x,y)
def art(icon):
 a=''
 if icon=='atom':
  for ang in [0,60,120]:a+=f'<g transform="rotate({ang} 100 90)">{ellipse(100,90,75,27,"none",ink,2)}</g>'
  a+=ellipse(100,90,12,12,red)+ellipse(174,90,5,5,ink)
 elif icon=='wave':
  for j in range(5):
   d='M'+ ' L'.join(f'{x} {85+j*11+math.sin(x/8+j*.8)*(x/10):.1f}' for x in range(14,190,3));a+=path(d,s=red if j==2 else ink,w=1.8)
 elif icon=='telescope':
  for dx,dy in [(0,0),(38,0),(-38,0),(19,-33),(-19,-33),(19,33),(-19,33)]:
   cx,cy=100+dx,75+dy; a+=path('M'+'L'.join(f'{cx+21*math.cos(math.radians(i*60)):.1f} {cy+21*math.sin(math.radians(i*60)):.1f}' for i in range(6))+'Z','#baa17a',ink,1.3)
  a+=path('M55 115L145 115L158 139H42Z',dark)+path('M86 139L65 167M112 139L138 167',s=ink,w=4)
 elif icon=='dna':
  for phase in [0,math.pi]: a+=path('M'+'L'.join(f'{100+43*math.sin(y/16+phase):.1f} {y}' for y in range(18,166,2)),s=red if phase else ink,w=3)
  for y in range(22,166,9): a+=path(f'M{100+43*math.sin(y/16):.1f} {y}H{100-43*math.sin(y/16):.1f}',s=ink,w=1)
 elif icon=='vial':
  for x,y in [(45,60),(97,35),(137,73)]:a+=rect(x,y+15,32,89,'#b2a287',ink,2)+rect(x+3,y+43,26,44,paper)+rect(x-2,y,36,19,dark)+text(x+16,y+69,'+',18,red)
 elif icon=='heart':
  a+=path('M99 160C80 144 25 101 29 61C34 18 80 22 100 53C121 17 166 20 173 62C178 104 121 144 99 160Z',red)+path('M33 95H70L82 69L102 117L121 85H170',s=paper,w=3)
 elif icon=='globe':
  a+=ellipse(100,86,67,67,'#b7b09a')+ellipse(100,86,30,67)+ellipse(100,86,67,27)+path('M34 86H166M100 19V153M48 43Q100 63 152 43M48 129Q100 109 152 129',s=ink,w=1)+path('M61 35L83 38L96 59L84 77L105 86L99 115L85 127L70 101L62 76L44 62Z','#777b62')+path('M114 42L140 37L157 60L144 73L126 73L132 92L118 122L107 103L108 78L98 64Z','#777b62')
 elif icon in ['leaf','sun','drop']:
  a+=path('M99 164Q91 89 108 38M100 135Q51 120 37 73Q83 77 103 114M104 108Q141 105 165 51Q116 52 104 108M105 69Q76 51 84 19Q112 31 105 69', '#81856a',ink,2)+ellipse(148,35,17,17,'#b49663',ink,1)
 elif icon in ['people','book','tools']:
  a+=path('M17 57Q59 39 100 63Q141 39 183 57V145Q140 132 100 151Q55 132 17 145Z',paper,ink,3)+path('M100 63V151',s=ink,w=2)
  for y in range(72,134,11): a+=path(f'M30 {y}Q63 {y-5} 87 {y+5}M113 {y+5}Q138 {y-5} 170 {y}',s=ink,w=1)
 else:a+=ellipse(100,85,55,55,'#ac9476')+path('M55 85H145M100 40V130',s=ink,w=3)
 return a+scratch(15,15,170,155,70,.15)

def character(curator=False,portrait=False):
 # expressive ink drawing, independent silhouette and costume.
 coat='#5b5b4b' if curator else '#873f34'; hair='#d5ccba' if curator else '#322d28'; skin='#e6d4b0'
 b=path('M39 143Q21 160 19 218L13 280L83 280L82 219Q80 166 63 143Z',coat,ink,3)
 b+=path('M39 143L47 188L64 143M47 188V274M24 173L31 238L14 263M73 174L66 236L86 253',s=ink,w=2)
 b+=path('M40 143L47 155L57 146V128H40Z',skin,ink,2)
 b+=path('M24 73Q19 37 48 28Q76 23 85 51L85 87L96 101L85 105L83 123Q67 145 47 133Q28 121 24 96Z',skin,ink,2.5)
 b+=path('M22 86Q5 51 28 31Q56 7 82 32Q97 44 85 71L79 52L67 69L60 46L49 68L38 53L32 92Z',hair,ink,3)
 b+=path('M67 83Q75 79 82 84M71 88L78 88M77 115Q83 117 86 113M27 89Q12 82 19 98L29 102',s=ink,w=2)
 b+=ellipse(77,88,2,3,ink,'none')
 if curator:b+=ellipse(75,88,13,9,'none',ink,1.5)+path('M62 88L37 85M88 89L93 91',s=ink,w=1.5)+path('M30 43Q43 17 71 32M34 51Q53 23 81 44',s='#736d60',w=1.2)
 else:b+=path('M26 42Q42 22 67 31M27 51Q46 30 73 39',s='#8c7963',w=1.2)+path('M33 157L74 215L62 231L22 177Z','#b7a481',ink,2)+rect(52,222,39,40,'#8e7757')+rect(58,226,27,29,'url(#hatch)','none')
 b+=path('M13 278L19 333L12 356H42L47 284L56 333L53 356H85L79 275Z',dark,ink,2.6)+path('M12 356H42V365H7Q0 360 12 356M53 356H85L92 364H51Z',ink,ink,2)
 b+=path('M19 219L13 251Q9 263 18 267Q27 262 29 250L32 222M67 219L80 250Q88 264 94 253L82 218',skin,ink,2)
 b+=scratch(22,158,51,116,75,.35)+scratch(24,286,48,57,36,.4)
 if portrait:return group(b,15,-18,1.28)
 return b
write('traveler',character(),100,370)
write('curator',character(True),100,370)
write('traveler-portrait',rect(0,0,160,160,'#c7b89a')+rect(0,0,160,160,'url(#hatch)','none')+character(portrait=True),160,160)
write('curator-portrait',rect(0,0,160,160,'#b7b09a')+rect(0,0,160,160,'url(#hatch)','none')+character(True,True),160,160)
write('narrator-portrait',rect(0,0,160,160,'#403a33')+ellipse(80,80,54,54,'none','#d2c19f',1)+path('M24 81Q80 28 136 81Q80 132 24 81Z','#d2c19f','#b2a386',2)+ellipse(80,81,18,26,ink)+ellipse(84,74,5,6,paper,'none'),160,160)
parts=[]
def cut(scene, spot, body, x,y,w,h):
 name=scene+'-'+str(len([a for a in parts if a['scene']==scene])+1)
 raw=svg(body,w,h).replace(f'viewBox="0 0 {w} {h}"',f'viewBox="{x} {y} {w} {h}"')
 (OUT/(name+'.svg')).write_text(raw)
 parts.append(dict(scene=scene,spot=spot,asset=name,x=x,y=y,w=w,h=h))
colors={'hall':('#d6c9ac','#9b947d'),'science':('#c5c6b7','#90958b'),'health':('#d8cbb8','#a69b90'),'planet':('#c8cbb0','#92977a'),'people':('#d8c5a5','#a4977e'),'atelier':('#c9c4b8','#a39a8b')}
archives={a['id']:a for a in ctx['archives']}
for scene in ctx['scenes']:
 id=scene['id']; b=wall(colors[id]);
 if id=='hall':
  b+=text(600,30,'MUSÉE DES POSSIBLES',23,'#e2d3b5')+text(600,52,'2006  —  2046',13,'#c7b89a')
  b+=text(127,121,'I',26)+text(352,121,'II',26)+text(577,121,'III',26)+text(802,121,'IV',26)
  for s in scene['spots']:
   if s['type']=='door':cut(id,s,arch(s['x'],s['y'],s['w'],s['h'],s['label']),s['x']-6,s['y']-40,s['w']+12,s['h']+46)
  for x in [220,445,670,895]: b+=column(x)
  b+=rect(907,484,105,24,'#7d7059')+rect(914,508,91,40,'#a09376')+rect(914,508,91,40,'url(#hatch)','none')
  cut(id,next(s for s in scene['spots'] if s['type']=='npc'),group(character(True),931,316,.70),930,315,72,262)
 else:
  b+=text(600,42,scene['name'].upper(),22,'#e2d3b5')
  for x in [148,1022]:b+=column(x)
  for s in scene['spots']:
   if s['type']=='door':cut(id,s,arch(s['x'],s['y'],s['w'],s['h'],s['label']),s['x']-6,s['y']-40,s['w']+12,s['h']+46)
   elif s['type']=='archive':
    base=b; b=''; a=archives[s['target']]; x=s['x']; y=s['y'];
    b+=path(f'M{x+119} 85V132M{x+96} 132H{x+142}',s=ink,w=2)+path(f'M{x+92} 132Q{x+119} 104 {x+146} 132Z','#8c795e')
    # The collection changes presentation with the room: framed scientific plates,
    # specimens in cases, botanical prints and documents on reading stands.
    if id=='science':
     b+=frame(x+16,y+18,206,214,group(art(a['icon']),3,14,1))
     for k in range(12):
      xx=x+25+R.uniform(0,187); yy=y+29+R.uniform(0,185)
      b+=path(f'M{xx:.1f} {yy-2:.1f}v4m-2 -2h4',s='#726b59',w=.5)
    elif id=='health':
     b+=rect(x+15,y+18,208,214,'#8e8272',ink,3)+rect(x+23,y+27,192,192,'#c9c4b5',ink,2)
     b+=group(art(a['icon']),x+21,y+35,.98)+path(f'M{x+30} {y+76}l46 -42M{x+30} {y+102}l72 -68M{x+160} {y+206}l48 -43',s='#efe6d2',w=2)
     b+=rect(x+12,y+215,214,17,'#6d6255')
    elif id=='planet':
     b+=frame(x+16,y+18,206,214,group(art(a['icon']),3,14,1))
     for side in [0,1]:
      vx=x+6+side*227
      b+=path(f'M{vx} 465Q{vx+(-1 if side else 1)*24} 410 {vx} 344',s='#565c48',w=2)
      for j in range(5):
       yy=355+j*21; dx=14 if j%2==0 else -14
       b+=path(f'M{vx} {yy}q{dx} -19 {dx*1.35} -7q{-dx*.3} 14 {-dx*1.35} 7Z','#83886b',ink,1)
    else:
     b+=rect(x+14,y+35,210,182,'#796950',ink,3)+rect(x+21,y+42,196,168,'#e3d6b7')
     b+=group(art(a['icon']),x+30,y+39,.88)+path(f'M{x+10} {y+218}h218l-12 15h-194Z','#b39b74')
     b+=path(f'M{x+30} {y+233}v11M{x+208} {y+233}v11',s=ink,w=3)
    b+=rect(x+31,y+246,176,42,'#e6d9bb',ink,1)+text(x+119,y+263,a['year'],15,red)+text(x+119,y+279,'ARCHIVE' if s['era']=='real' else 'FUTUR POSSIBLE',10)
    b+=rect(x+10,466,218,14,'#74654f')+rect(x+26,480,186,25,'#a4977c')+rect(x+26,480,186,25,'url(#hatch)','none')
    cut(id,s,b,x-32,80,s['w']+64,432); b=base
   elif s['type']=='activity':
    base=b;b='';x=s['x'];b+=frame(x+63,155,204,175,group(art('book' if s['target']=='quiz' else 'globe'),3,3,.94))
    b+=rect(x+12,351,306,20,'#77664e')+rect(x+30,372,270,120,'#a1957b')+rect(x+30,372,270,120,'url(#hatch)','none')+rect(x+85,389,160,35,paper)+text(x+165,412,s['label'],14)
    cut(id,s,b,x,140,s['w'],365);b=base
 # hand-drawn border and stage shadows, no perspective geometry.
 b+=path('M0 0H1200V680H0Z',s=ink,w=10)+text(22,666,'HORIZON  /  '+scene['number'],11,'#ded0b2','start')+text(1178,666,'LES CHOSES QUI RESTENT',11,'#ded0b2','end')
 write(id,b)

(ROOT/'data/engine-art-map.json').write_text(json.dumps(parts,ensure_ascii=False,indent=2))
