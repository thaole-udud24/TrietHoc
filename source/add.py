import json,random,re,difflib
exec(open('/home/claude/p/gt/f.py').read().split('def f')[0].replace("open('gt.txt')","open('/home/claude/p/gt/gt.txt')"))
RNG={'1':(3,65),'2':(66,147),'3':(148,214)}
def load():
    out=[]
    for c in '123':
        for n,l in enumerate(open(f'new{c}.txt',encoding='utf-8').read().strip().split('\n')):
            x=l.split('|');assert len(x)==9,(c,n,l)
            out.append(x)
    return out
def page(anchor,c):
    a=st(anchor);lo,hi=RNG[c]
    hit=[i+1 for i,s in enumerate(S) if lo<=i+1<=hi and a in s]
    return hit

RNG['0']=(3,214)
def loadg():
    out=[]
    for g in '1234':
        for n,l in enumerate(open(f'g{g}.txt',encoding='utf-8').read().strip().split('\n'),1):
            x=l.split('|');assert len(x)==9,(g,n,l[:60]);out.append((g,n,x))
    return out

def words(s): return set(re.findall(r'\w+',st(s)))
def main():
    d=json.load(open('q.json'))
    d['bank']=[q for q in d['bank'] if not q['id'].startswith('W')]
    rng=random.Random(11)
    for n,x in enumerate(load(),1):
        t,lv,q,c,w1,w2,w3,e,an=x
        hit=page(an,t[0]);assert hit,(q,an)
        k=words(q+' '+c+' '+e)
        pg=max(hit,key=lambda p:len(k&words(O[p-1])))
        o=[c,w1,w2,w3];assert len(set(o))==4,q
        rng.shuffle(o)
        d['bank'].append({'id':f'W{n:03d}','t':t,'lv':lv,'q':q,'o':o,'a':o.index(c),'e':f'{e} (Cơ sở: Giáo trình, tr. {pg} PDF)'})
    d['bank']=[q for q in d['bank'] if q['id'][0]!='G']
    for n,(g,_,x) in enumerate(loadg(),1):
        t,lv,q,c,w1,w2,w3,e,an=x
        hit=page(an,'0');assert hit,(q,an)
        k=words(q+' '+c+' '+e)
        pg=max(hit,key=lambda p:len(k&words(O[p-1])))
        o=[c,w1,w2,w3];assert len(set(o))==4,q
        rng.shuffle(o)
        d['bank'].append({'id':f'G{n:03d}','g':int(g),'t':t,'lv':lv,'q':q,'o':o,'a':o.index(c),'e':f'{e} (Cơ sở: Giáo trình, tr. {pg} PDF)'})
    json.dump(d,open('q.json','w'),ensure_ascii=False)
    print('bank',len(d['bank']))
    new=len([q for q in d['bank'] if q['id'][0]=='W'])
    inex={i for e in d['exams'] for i in e}
    per=[sum(q['t'][0]==c and q['id'] not in inex and not q.get('g') for q in d['bank']) for c in '123']
    r=open('BAO-CAO-KIEM-DINH.md',encoding='utf-8').read().split('\n## Bổ sung sau kiểm định')[0]
    open('BAO-CAO-KIEM-DINH.md','w',encoding='utf-8').write(r.rstrip()+f'''

## Bổ sung sau kiểm định

- Thêm {new} câu ôn chương mới (mã W001–W{new:03d}), ngân hàng hiện có {len(d['bank'])} câu.
- Mỗi câu mới được soạn theo giáo trình, có cụm từ neo được máy đối chiếu tìm thấy trong đúng phạm vi chương; đã lọc câu trùng với ngân hàng cũ.
- Mức kiểm tra thấp hơn đợt kiểm định ở trên: neo chỉ xác nhận nội dung có trong giáo trình, chưa phải soát độc lập từng phương án; chưa có giảng viên duyệt. Số liệu "đạt/sửa/loại" ở trên không bao gồm các câu này.
- Thêm 4 bộ ôn chuyên đề (mã G): {', '.join(f"nhóm {g}: {sum(q.get('g')==g for q in d['bank'])} câu" for g in (1,2,3,4))}. Cùng mức kiểm tra như trên. Ví dụ vận dụng, tục ngữ là liên hệ minh họa do người soạn đặt ra, giáo trình không nêu trực tiếp.
- Ôn theo chương gồm mọi câu ngoài 3 đề (kể cả câu chuyên đề): {', '.join(f"Chương {c}: {sum(q['t'][0]==c and q['id'] not in inex for q in d['bank'])}" for c in '123')}.
- Phần lý thuyết "Theo chủ đề" do người soạn viết lại theo giáo trình, chưa được đối chiếu từng dòng hay giảng viên duyệt.
- Một số câu cũ có đáp án đúng dài hơn các phương án nhiễu (có thể gợi ý đáp án); chưa sửa hết.
- 3 đề tổng hợp giữ nguyên.
''')
import sys
if sys.argv[0].endswith('add.py'): main()
