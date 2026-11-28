#!/usr/bin/env python3
"""Refresh browser-compatible previews from the existing publication PDF figures.

Requires pdfplumber and Poppler (pdftoppm). Run from any directory.
The PNG files are versioned; routine Quarto rendering needs no Python step.
"""
from pathlib import Path
import os,re,json,subprocess
import pdfplumber
root=Path(__file__).resolve().parents[1];report=[]
env=os.environ.copy()
# This article has several PDFs; keep the selected figure rather than the full paper.
selected_pdf={'paper_ShadowRateReal':'fig_probs2.pdf'}
for qmd in sorted((root/'papers').glob('*/index.qmd')):
 s=qmd.read_text();source=qmd.parent/selected_pdf.get(qmd.parent.name,'figure.pdf')
 if not source.exists():continue
 m=re.search(r'^image:\s*"([^"\n]+)"\s*$',s,re.M)
 if not m:continue
 with pdfplumber.open(source) as pdf:
  page=pdf.pages[0];w,h=page.width,page.height
  graphic=[]
  for obj in page.rects+page.curves+page.lines+page.images:
   x0,x1,top,bottom=obj.get('x0',0),obj.get('x1',0),obj.get('top',0),obj.get('bottom',0)
   if top<.08*h or bottom>.93*h:continue
   if (x1-x0)*(bottom-top)>.8*w*h:continue
   if x1>x0 or bottom>top:graphic.append((x0,top,x1,bottom))
  if graphic:
   box=(min(z[0] for z in graphic),min(z[1] for z in graphic),max(z[2] for z in graphic),max(z[3] for z in graphic))
   if box[2]-box[0]>.28*w and box[3]-box[1]>.12*h:
    box=(max(0,box[0]-34),max(0,box[1]-34),min(w,box[2]+34),min(h,box[3]+36))
   else:box=(0,0,w,h)
  else:box=(0,0,w,h)
 scale=2
 x,y=int(box[0]*scale),int(box[1]*scale);width=max(1,int((box[2]-box[0])*scale));height=max(1,int((box[3]-box[1])*scale))
 subprocess.run(['pdftoppm','-f','1','-l','1','-r','144','-x',str(x),'-y',str(y),'-W',str(width),'-H',str(height),'-png','-singlefile',str(source),str(qmd.parent/'thumbnail')],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
 s=s[:m.start()]+'image: "thumbnail.png"'+s[m.end():]
 if not re.search(r'^image-alt:',s,re.M):
  title=re.search(r'^title:\s*"([^\n]+)"',s,re.M)[1]
  s=s.replace('image: "thumbnail.png"','image: "thumbnail.png"\nimage-alt: '+json.dumps('Illustration for '+title))
 qmd.write_text(s);report.append({'paper':qmd.parent.name,'box':box,'size':[width,height]})
 print('Rendered',qmd.parent.name,flush=True)
print('Refreshed',len(report),'publication thumbnails.')
