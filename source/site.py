import json,re,base64,subprocess,os,zipfile,shutil
from cards import CARDS
raw=open('/mnt/user-data/uploads/2e13348f-H__th_ng_h_a_Tri_t_h_c.md',encoding='utf-8').read().split('\n')
imgs={m[1]:m[2] for l in raw for m in [re.match(r'\[(image\d+)\]: <(data:image/png;base64,[^>]+)>',l)] if m}
L=[l for l in raw if not l.startswith('[image')]
def seg(a,b): return '\n'.join(L[a-1:b-1])
def html(md):
    md=md.replace('$\\rightarrow$','→')
    h=subprocess.run(['pandoc','-f','markdown','-t','html'],input=md,capture_output=True,text=True,check=True).stdout
    h=re.sub(r'<a href="#[^"]*">(.*?)</a>',r'\1',h,flags=re.S)
    h=re.sub(r'<img[^>]*src="(image\d+)"[^>]*>',lambda m:f'<img src="{imgs[m[1]]}" alt="Sơ đồ">',h)
    h=re.sub(r' id="[^"]*"','',h)
    return h.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')
def pre(md): return re.sub(r'!\[\]\[(image\d+)\]',r'![](\1)',md)
def find(pat,start=0):
    return next(i+1 for i,l in enumerate(L) if i>=start and re.match(pat,l))
b1=2869; b2=find(r'# \*\*PHẦN II\. CHƯƠNG 2',b1); b3=find(r'# \*\*PHẦN III',b2); c3=4093
qz=find(r'## PHẦN III\. NGÂN HÀNG',c3); summ=find(r'## PHẦN II\. TÓM TẮT',c3)
docs=[('Chương 1: Khái luận triết học',pre(seg(b1,b2))),('Chương 2: Duy vật biện chứng',pre(seg(b2,b3))),
('Chương 3: Duy vật lịch sử',pre(seg(c3,summ))),
('So sánh, nhân vật, tình huống, sơ đồ (Ch. 1–2)',pre(seg(b3,c3))),('Tóm tắt và từ khóa Chương 3',pre(seg(summ,qz))),
('Bản tóm lược Chương 1–2',pre(seg(85,819)))]
from core import KEYS,CONF
import html as H
def parts(md):
    out={};h1='';h2=''
    for l in md.split('\n'):
        a=re.match(r'# \*\*PHẦN ([IVX]+)',l);b=re.match(r'## \*\*(\d+)',l)
        if a: h1=a[1];h2=''
        if b and h1 in ('III','VI','VII'): h2=b[1]
        out.setdefault((h1,h2),[]).append(l)
    return {k:'\n'.join(v) for k,v in out.items()}
P3,P5=parts(docs[3][1]),parts(docs[5][1])
pick=lambda P,*ks:'\n\n'.join(P[k] for k in ks)
def rng(h,a,b): return [(h,str(i)) for i in range(a,b+1)]
CH3=open('ch3.md',encoding='utf-8').read()
def keys(c):
    return ('<h2>Từ khóa phải thuộc</h2><p class="mut">“tr.” là số trang trong file PDF giáo trình.</p><div class="tw"><table class="keys"><tr><th>Từ khóa</th><th>Ý chính</th><th>tr.</th></tr>'
     +''.join(f'<tr><th>{H.escape(k)}</th><td>{H.escape(v)}</td><td>{p}</td></tr>' for k,v,p in KEYS[c])+'</table></div>')
def conf(c):
    return ('<h2>Chỗ dễ nhầm</h2>'+''.join(f'<section class="cf"><h3>{H.escape(t)}</h3><div><p>{H.escape(a)}</p><p>{H.escape(b)}</p></div><p class="tip"><b>Cách phân biệt:</b> {H.escape(m)} <span class="mut">(tr. {p})</span></p></section>' for t,a,b,m,p in CONF[c]))
def sec(n,h): return {'n':n,'h':h}
def chap(n,c,lesson,compare,extra,summary):
    return {'n':n,'s':[sec('Bài học',html(lesson)),sec('Từ khóa',keys(c)),sec('Dễ nhầm',conf(c)),sec('So sánh & sơ đồ',html(compare))]+extra+[sec('Tóm tắt',html(summary))]}
T=[chap('Khái luận triết học','1',docs[0][1],pick(P3,*rng('III',1,5),('VI','1'),('VII','1')),
     [sec('Nhân vật',html(pick(P3,('IV',''))))],pick(P5,('I',''),*rng('III',1,5),('VI','1'))),
   chap('Duy vật biện chứng','2',docs[1][1],pick(P3,*rng('III',6,12),('VI','2'),('VI','3'),('VII','2')),
     [sec('Tình huống',html(pick(P3,('V',''))))],pick(P5,('II',''),*rng('III',6,12),('VI','2'),('VI','3'))),
   chap('Duy vật lịch sử','3',docs[2][1],CH3,[],docs[4][1])]
TM={m[0]:m[1] for m in re.findall(r'^@(\w\w)\n(.*?)(?=^@|\Z)',open('topics.md',encoding='utf-8').read(),re.M|re.S)}
assert len(TM)==17
for i,c in enumerate(T):
    md=''.join(TM[k] for k in sorted(TM) if k[0]==str(i+1))
    names=[x['n'] for x in CARDS if x['c'][0]==str(i+1)]
    mm=f'<div class="mind"><b>Chương {i+1}</b><ul>'+''.join(f'<li>{H.escape(x["n"])}<span>{H.escape(x["kw"])}</span></li>' for x in CARDS if x['c'][0]==str(i+1))+'</ul></div>'
    c['s'].insert(0,sec('Theo chủ đề','<h1>Sơ đồ chương</h1>'+mm+html(md)))
d=json.load(open('q.json'))
data={'theory':T,'cards':CARDS,'bank':d['bank'],'exams':d['exams']}
os.makedirs('../site',exist_ok=True)
open('../site/data.js','w').write('window.DATA='+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+';')
for f in ['index.html','style.css','app.js','README.md','netlify.toml']: shutil.copy(f,'../site/'+f)
h=open('index.html').read()
h=h.replace('<link rel="stylesheet" href="style.css">','<style>'+open('style.css').read()+'</style>')
for f in ['data.js','app.js']:
    h=h.replace(f'<script src="{f}"></script>','<script>'+open('../site/'+f).read()+'</script>')
os.makedirs('../out',exist_ok=True)
open('../out/On-thi-Triet-hoc-Mac-Lenin.html','w').write(h)
with zipfile.ZipFile('../out/website-triet-hoc.zip','w',8) as z:
    for f in ['index.html','style.css','app.js','data.js','README.md','netlify.toml']: z.write('../site/'+f,f)
    for f in ['site.py','cards.py','core.py','ch3.md','add.py','topics.md','new1.txt','new2.txt','new3.txt','g1.txt','g2.txt','g3.txt','g4.txt','q.json','audit_data.py','basis.txt']: z.write(f,'source/'+f)
    z.write('BAO-CAO-KIEM-DINH.md','BAO-CAO-KIEM-DINH.md')
print([(t['n'],[(x['n'],len(x['h'])) for x in t['s']]) for t in T])
