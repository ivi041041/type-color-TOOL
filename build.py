from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import json,base64,gzip
p=Path(__file__).parent
palette=['#0ad8c3','#ff3db7','#cc8130','#ffe508','#0096ff','#ed1c24']
fonts={}; data={}; outlines={}; asc=0;desc=0
def woff2_b64(raw):
 f=TTFont(BytesIO(raw));f.flavor='woff2'
 out=BytesIO();f.save(out)
 return base64.b64encode(out.getvalue()).decode()
# 中文字体：思源黑体 Source Han Sans SC（= Noto Sans CJK SC，SIL OFL 1.1），可自由再分发
# 拉丁字体：JetBrains Mono Light（OFL 1.1）
font_sources=[('han',p/'han-source-sans.zip','SourceHanSansSC-Regular.otf'),
              ('latin',p/'latin-light.zip','JetBrainsMono-Light.ttf')]
for key,zname,member in font_sources:
 with ZipFile(zname) as z:
  raw=z.read(member)
  f=TTFont(BytesIO(raw));upm=f['head'].unitsPerEm
  print(json.dumps({'字体':f['name'].getDebugName(1),'字重':f['OS/2'].usWeightClass},ensure_ascii=False))
  original_paths={};original_gs=f.getGlyphSet()
  for code,name in f.getBestCmap().items():
   svgpen=SVGPathPen(original_gs);original_gs[name].draw(TransformPen(svgpen,(1000/upm,0,0,1000/upm,0,0)));original_paths[chr(code)]=svgpen.getCommands()
  outlines[key]=original_paths
  if key=='han':
   original=f;source=original.getGlyphSet();order=original.getGlyphOrder();glyf={}
   for name in order:
    pen=TTGlyphPen(None);source[name].draw(Cu2QuPen(pen,max_err=0.5,reverse_direction=True));glyf[name]=pen.glyph()
   fb=FontBuilder(upm,isTTF=True);fb.setupGlyphOrder(order);fb.setupCharacterMap(original.getBestCmap());fb.setupGlyf(glyf)
   fb.setupHorizontalMetrics(original['hmtx'].metrics);fb.setupHorizontalHeader(ascent=original['hhea'].ascent,descent=original['hhea'].descent)
   fb.setupNameTable({'familyName':'SourceHanSansSC Web','styleName':'Regular','uniqueFontIdentifier':'SourceHanSansSC-Web','fullName':'Source Han Sans SC Web','psName':'SourceHanSansSC-Web','version':'Version 1.0'})
   fb.setupOS2(sTypoAscender=original['hhea'].ascent,sTypoDescender=original['hhea'].descent,usWinAscent=original['OS/2'].usWinAscent,usWinDescent=original['OS/2'].usWinDescent,usWeightClass=original['OS/2'].usWeightClass,fsType=original['OS/2'].fsType)
   fb.setupPost();fb.setupMaxp()
   for rec in original['name'].names:
    if rec.nameID in (0,7,8,9,13,14):fb.font['name'].names.append(rec)
   out=BytesIO();fb.font.save(out);raw=out.getvalue();f=TTFont(BytesIO(raw))
  gs=original_gs;bounds={}
  asc=max(asc,f['hhea'].ascent/upm*1000);desc=max(desc,-f['hhea'].descent/upm*1000)
  for code,name in f.getBestCmap().items():
   g=gs[name];pen=BoundsPen(gs);g.draw(pen);b=pen.bounds
   bounds[chr(code)]=[round(b[0]/upm*1000,5) if b else 0,round(b[2]/upm*1000,5) if b else 0,round(g.width/upm*1000,5)]
  fonts[key]=woff2_b64(raw);data[key]=bounds
def gz(obj):
 payload=json.dumps(obj,ensure_ascii=True,separators=(',',':')).encode()
 return base64.b64encode(gzip.compress(payload,compresslevel=9)).decode()
html=(p/'studio.template.html').read_text()
opentype_js=(p/'vendor'/'opentype.min.js').read_text()
for key,value in {'__OPENTYPE_JS__':opentype_js,'__FONT__':fonts['latin'],'__FONT_HAN__':fonts['han'],'__PALETTE__':json.dumps(palette),'__METRICS__':json.dumps({'upm':1000,'asc':asc,'desc':desc}),'__GLYPH_PATHS_GZ__':gz(outlines),'__GLYPH_BOUNDS_GZ__':gz(data)}.items():html=html.replace(key,value)
(p/'index.html').write_text(html)
(p/'字块-思源黑.html').write_text(html)
print(json.dumps({'字形数量':{k:len(v) for k,v in data.items()},'字节数':len(html.encode()),'MB':round(len(html.encode())/1024/1024,2),'统一上升高度':asc,'统一下降高度':desc},ensure_ascii=False))
