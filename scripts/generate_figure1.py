#!/usr/bin/env python3
"""Generate the conceptual Figure 1 as vector PDF. Use an existing self-contained scientific schematic."""
from pathlib import Path
import io
import fitz
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE=Path(__file__).resolve().parent

fonts={
 'S':'/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',
 'SB':'/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
 'R':'/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',
 'RB':'/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',
 'RI':'/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf',
}
for key,p in fonts.items(): pdfmetrics.registerFont(TTFont('B_'+key,p))
W,H=595.276,841.89
NAVY=HexColor('#233444');GRAY=HexColor('#64717B');GREEN=HexColor('#446D5D');AMBER=HexColor('#8A6A35');RED=HexColor('#925850')
PALE_BLUE=HexColor('#F4F7F9');PALE_GREEN=HexColor('#EFF5F1');PALE_AMBER=HexColor('#F9F5ED');PALE_RED=HexColor('#F8F1EF');LINE=HexColor('#D7DFE3')

def t(c,x,y,txt,size=10,font='S',fill=NAVY):
 c.setFillColor(fill);c.setFont('B_'+font,size);c.drawString(x,y,txt)

def textlines(c,x,y,lines,size=10,leading=13,font='S',fill=NAVY):
 for li in lines:
  t(c,x,y,li,size,font,fill); y-=leading

def box(c,x,y,w,h,fill=PALE_BLUE,stroke=LINE,r=8):
 c.setFillColor(fill);c.setStrokeColor(stroke);c.setLineWidth(.9)
 c.roundRect(x,y,w,h,r,fill=1,stroke=1)

def v_arrow(c,x,top,bottom,kind='solid',color=GREEN):
 c.setStrokeColor(color);c.setFillColor(color);c.setLineWidth(1.7)
 c.setDash(4,3) if kind=='dashed' else c.setDash([])
 c.line(x,top,x,bottom+5)
 c.setDash([])
 p=c.beginPath();p.moveTo(x,bottom);p.lineTo(x-3.5,bottom+6);p.lineTo(x+3.5,bottom+6);p.close()
 c.drawPath(p,stroke=0,fill=1)

def create_figure_pdf():
 buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(W,H),pageCompression=1)
 c.setTitle('Figure 1 — Evidence and inference levels in Bernard et al. (2019)')
 # match original running head
 t(c,85,H-49,'WALSH   |   METHODOLOGICAL COMMENTARY',8.4,'R',NAVY)
 label='BODY-INVERSION EVIDENCE';tw=pdfmetrics.stringWidth(label,'B_R',8.4)
 t(c,510-tw,H-49,label,8.4,'R',NAVY)
 c.setStrokeColor(NAVY);c.setLineWidth(.6);c.line(85,H-53,510,H-53)

 t(c,85,754,'Figure 1. From image manipulation to objectification',15.0,'RB',NAVY)
 textlines(c,85,735,[
 'Which inferences are established by the EEG experiments, and which remain interpretations?',
 'Solid arrow: directly measured contrast. Dashed arrows: non-unique or unvalidated inference.'
 ],8.6,13,'S',GRAY)

 # Treatment box and co-varying image attributes
 box(c,85,602,202,99,PALE_BLUE)
 t(c,99,681,'A  EXPERIMENTAL CONTRAST',9.5,'SB',NAVY)
 textlines(c,99,657,[
 'Suggestive versus nonsuggestive',
 'photographs of the same small',
 'set of model identities'
 ],10,14,'S',NAVY)
 t(c,99,618,'Treatment comparisons are defined',8.5,'S',GRAY)

 box(c,305,602,205,99,PALE_AMBER)
 t(c,319,681,'CO-VARYING IMAGE FEATURES',9.2,'SB',AMBER)
 textlines(c,319,657,[
 'Limb arrangement, self-touch,',
 'silhouette and localized salience',
 'also differ between photographs'
 ],9.8,14,'S',NAVY)
 t(c,319,618,'Not separately randomized',8.5,'S',AMBER)

 # arrows converging to measured signal
 c.setStrokeColor(GREEN);c.setLineWidth(1.7)
 c.line(186,601,186,584);c.line(186,584,297,584)
 c.setStrokeColor(AMBER);c.setDash(4,3);c.line(407,601,407,584);c.line(407,584,297,584);c.setDash([])
 v_arrow(c,297,584,567,'solid',GREEN)

 box(c,85,473,425,93,PALE_GREEN,HexColor('#BBD1C4'))
 t(c,100,545,'B  OBSERVED EEG RESULT',10.2,'SB',GREEN)
 textlines(c,100,524,[
 'N170 posture-by-orientation interactions: Experiment 2, F(1,19) = 14.18;',
 'Experiment 3, F(1,18) = 10.43. Effects concern the tested photographs.'
 ],9.7,14,'S',NAVY)
 t(c,100,487,'SUPPORTED: pose-conditioned modulation of the N170 inversion contrast',9,'SB',GREEN)

 v_arrow(c,297,472,441,'dashed',AMBER)
 box(c,85,347,425,94,PALE_AMBER,HexColor('#DAC8A4'))
 t(c,100,420,'C  PROCESSING INTERPRETATION',10.2,'SB',AMBER)
 textlines(c,100,397,[
 'Reduced configural or increased local-feature processing may contribute',
 'to the contrast; perceptual geometry and attention are not isolated.'
 ],9.8,14,'S',NAVY)
 t(c,100,360,'PLAUSIBLE, BUT NOT A UNIQUE DIAGNOSIS OF PROCESSING STRATEGY',8.9,'SB',AMBER)

 v_arrow(c,297,347,316,'dashed',RED)
 box(c,85,221,425,95,PALE_RED,HexColor('#DDC4BE'))
 t(c,100,295,'D  SOCIAL-PSYCHOLOGICAL CLAIM',10.2,'SB',RED)
 textlines(c,100,273,[
 'Cognitive objectification (e.g., diminished attribution of agency',
 'or personhood) was not independently measured in these experiments.'
 ],9.7,14,'S',NAVY)
 t(c,100,235,'CONSTRUCT-LEVEL INFERENCE NOT INDEPENDENTLY VALIDATED',9,'SB',RED)

 # contextual note / complementary evidence
 c.setStrokeColor(LINE);c.line(85,201,510,201)
 t(c,85,184,'COMPLEMENTARY CLOTHING RESULT',9.4,'SB',NAVY)
 textlines(c,85,165,[
 'The inversion effect persisted for swimwear images. The pooled clothing interaction',
 'was small but does not assess heterogeneity across the experiments.'
 ],9.6,14,'S',NAVY)
 t(c,85,117,'Takeaway:',9.3,'SB',NAVY)
 textlines(c,134,117,[
 'A reliable EEG contrast does not by itself isolate sexual suggestiveness',
 'or independently validate cognitive objectification.'
 ],9.6,14,'S',NAVY)
 t(c,85,74,'Conceptual synthesis of Sections 3–6; statistics from Bernard et al. (2019).',8.2,'RI',GRAY)
 # sequential page number: original page5 printed 4; inserted figure printed 5
 footer='5';t(c,(W-pdfmetrics.stringWidth(footer,'B_R',9.3))/2,42,footer,9.3,'R',NAVY)
 c.showPage();c.save();buf.seek(0)
 (HERE.parent/'figures'/'Figure1_Inference_Architecture.pdf').write_bytes(buf.getvalue())
 return buf.getvalue()


if __name__ == '__main__':
    import fitz
    create_figure_pdf()
    raw_pdf=HERE.parent/'figures'/'Figure1_Inference_Architecture.pdf'
    d=fitz.open(raw_pdf)
    page=d[0]
    for r in [fitz.Rect(0,0,595,62),fitz.Rect(0,784,595,842)]:
        page.add_redact_annot(r,fill=(1,1,1))
    page.apply_redactions(images=0,graphics=0,text=0)
    d.save(HERE.parent/'figures'/'Figure1_Clean.pdf',garbage=4,deflate=True)
    print('Wrote vector Figure1_Clean.pdf')
