#!/usr/bin/env python3
"""Extract the content map of the merged v16 master deck (build/source/) into
build/master_map.json + its pictures into assets/deck/, so build_slides.py can
re-render every teaching slide in the Claude Code course design."""
import os, json, re, sys
from pptx import Presentation
from pptx.util import Emu
HERE=os.path.dirname(os.path.abspath(__file__))
SRC=os.path.join(HERE,"source","AI for eCommerce - Merged.pptx")
OUT=os.path.join(os.path.dirname(HERE),"assets","deck"); os.makedirs(OUT,exist_ok=True)
p=Presentation(SRC); M=[]
FOOT=re.compile(r"^(AI for eCommerce  ·  TGS-2026064474|© 2026 Tertiary Infotech Academy Pte Ltd|\d{1,3})$")
for i,s in enumerate(p.slides,1):
    rec=dict(n=i,texts=[],pics=[],tables=[])
    for sh in s.shapes:
        y=Emu(sh.top).inches if sh.top is not None else 0
        x=Emu(sh.left).inches if sh.left is not None else 0
        if sh.shape_type==13:
            ext=sh.image.ext; fn=f"s{i:03d}_{len(rec['pics'])+1}.{ext}"
            with open(os.path.join(OUT,fn),"wb") as f: f.write(sh.image.blob)
            rec["pics"].append(dict(file=fn,x=round(x,2),y=round(y,2),w=round(Emu(sh.width).inches,2),h=round(Emu(sh.height).inches,2)))
        elif sh.has_table:
            rec["tables"].append([[c.text for c in r.cells] for r in sh.table.rows])
        elif sh.has_text_frame:
            t=sh.text_frame.text.strip()
            if t and not FOOT.match(t) and y<6.95:
                rec["texts"].append(dict(t=t,x=round(x,2),y=round(y,2),w=round(Emu(sh.width).inches,2),h=round(Emu(sh.height).inches,2)))
    M.append(rec)
json.dump(M,open(os.path.join(HERE,"master_map.json"),"w"),indent=1,ensure_ascii=False)
print(len(M),"slides;",sum(len(r["pics"]) for r in M),"pictures")
