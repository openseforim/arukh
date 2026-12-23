"""Final mem or samekh? Measures the lower right corner of the last letter of every word in -ם/-ס on the scans.

  py -3.13 -I scripts/samekh_mem.py K N [leaf,leaf,...]     share K of N (0-based) of the leaves; run the shares side by side

Writes data/work/corner_K.jsonl, one row a word: part, line, leaf, word, measure, size of the hole, place on the scan. The corner of ם is square
(about 0.10, up to 0.17), that of ס is cut (about 0.24, from 0.19); over 0.33 is noise, null = the word was not found on the page.
Look at each word whose measure does not agree with its letter."""
import re,sys,json
from pathlib import Path
from difflib import SequenceMatcher as SM
import numpy as np, pymupdf
from PIL import Image
from scipy import ndimage as nd
sys.stdout.reconfigure(encoding="utf-8"); Image.MAX_IMAGE_PIXELS=None
K,N=int(sys.argv[1]),int(sys.argv[2]); only=set(map(int,sys.argv[3].split(","))) if len(sys.argv)>3 else None
R=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(R/"scripts")); import config as C
SC=R.parent/"openseforim-scans/scans/arukh"; O=R/"data/work"
b=lambda s:re.sub(r"[\u0591-\u05C7]","",s); H=re.compile("[א-ת]+")
fin=str.maketrans("ךםןףץ","כמנפצ"); norm=lambda w:w.translate(fin).replace("ס","מ")
pages={}
for f in sorted((R/"data/he").glob("part-*.he.txt")):
    p=int(f.name[5:-7]); seq=[]; leaf=None
    for ln,l in enumerate(open(f,encoding="utf-8"),1):
        for m in re.finditer(r"\{page:l(\d+)\}|([א-ת]+)",b(l)):
            if m[1]: leaf=int(m[1])
            else: seq.append((m[2],leaf,p,ln))
    first=next(x[1] for x in seq if x[1])
    for w,l,p,n in seq: pages.setdefault(l or first-1,[]).append((w,p,n))
leaves=sorted(pages); leaves=[l for l in leaves if not only or l in only][K::N]; docs={}; out=open(O/f"corner_{K}.jsonl","w",encoding="utf-8")
for lf in leaves:
    v=C.volume_of(lf); f=SC/"hb"/f"leaf_{lf}_hb.png"
    if not v or not f.exists(): print("no image",lf); continue
    im=np.asarray(Image.open(f).convert("L"))<128; hh,ww=im.shape; z=1.5 if ww>3000 else 1      # the images of volumes 1-2 are larger
    d=docs.get(v["pdf"]) or docs.setdefault(v["pdf"],pymupdf.open(SC/"pdf"/f"Hebrewbooks_org_{v['pdf']}.pdf"))
    P=d[lf-v["index_offset"]]; kx,ky=ww/P.rect.width,hh/P.rect.height
    W=[(w[0]*kx,w[1]*ky,w[2]*kx,w[3]*ky,w[4]) for w in P.get_text("words")]
    seq=[]
    for lo,hi in ((ww*.5,ww),(0,ww*.5)):
        rows=[]
        for w in sorted((q for q in W if lo<=(q[0]+q[2])/2<hi),key=lambda q:q[1]+q[3]):
            y=(w[1]+w[3])/2
            if rows and abs(rows[-1][0]-y)<40: rows[-1][1].append(w)
            else: rows.append([y,[w]])
        for y,r in rows:
            for w in sorted(r,key=lambda q:-q[0]):
                u=H.findall(w[4])
                if u: seq.append((norm(u[-1]),w,len(u)))
    mine=pages[lf]; A=[norm(x[0]) for x in mine]; B=[s[0] for s in seq]
    sm=SM(None,A,B,autojunk=False); pair={}
    for a,c,n in sm.get_matching_blocks():
        for i in range(n): pair[a+i]=c+i
    for a in range(len(A)):          # a word that the text layer reads badly, between two matched neighbours
        if a not in pair and a-1 in pair and a+1 in pair and pair[a+1]-pair[a-1]==2: pair[a]=pair[a-1]+1
    for a,(w,p,n) in enumerate(mine):
        if w[-1] not in "םס" or len(w)<2: continue
        if a not in pair: out.write(json.dumps([p,n,lf,w,None,None],ensure_ascii=False)+"\n"); continue
        x0,y0,x1,y1,t=seq[pair[a]][1]; h=y1-y0
        X0,Y0,X1,Y1=[max(0,int(z)) for z in (x0-14,y0-14,min(x1,x0+130),y1+14)]
        g=im[Y0:Y1,X0:X1]; lab,k=nd.label(g,np.ones((3,3))); best=None
        for i,s in enumerate(nd.find_objects(lab),1):
            H_,W_=s[0].stop-s[0].start,s[1].stop-s[1].start
            if H_ < 17 * z or W_ < 15 * z or H_ > 60 * z or W_ > 60 * z: continue
            if abs((s[0].start+s[0].stop)/2+Y0-(y0+y1)/2) > .35*h: continue
            if best is None or s[1].start<best[0]: best=(s[1].start,s,i,H_,W_)
        if not best: out.write(json.dumps([p,n,lf,w,None,None],ensure_ascii=False)+"\n"); continue
        _,s,i,H_,W_=best; G=(lab[s]==i)
        ii,jj=np.nonzero(G); dist=((H_-1-ii)/H_+(W_-1-jj)/W_).min()
        hole=nd.binary_fill_holes(G).sum()-G.sum()
        out.write(json.dumps([p,n,lf,w,round(float(dist),3),round(hole/(H_*W_),2),Y0+s[0].start,X0+s[1].start,H_,W_],ensure_ascii=False)+"\n")
out.close(); print(K,"done",len(leaves))
