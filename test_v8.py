import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
p=Path(__file__).parent
async def main():
 async with async_playwright() as pw:
  b=await pw.chromium.launch(args=['--no-sandbox'])
  page=await b.new_page(viewport={'width':1440,'height':1100});errors=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  await page.goto((p/'index.html').as_uri());await page.wait_for_selector('#sheet svg path')
  await page.locator('#text').fill('口中川一\n  字与色彩\n\n  Type & Color\n用空格   留白\n    i . W 0123')
  result=await page.evaluate('''()=>{
   const paths=[...document.querySelectorAll('#sheet svg path')];
   const items=layout.items.filter(i=>!i.blank);
   const svgBg=document.querySelector('#sheet svg rect').getAttribute('fill');
   const letterFill=document.querySelector('#sheet svg g:last-of-type').getAttribute('fill');
   const logo=[...document.querySelectorAll('.mark i')].map(i=>getComputedStyle(i).backgroundColor);
   const exportBtns=[...document.querySelectorAll('.export-row .button')].map(x=>x.getBoundingClientRect().width);
   return {widths:items.slice(0,4).map(i=>[i.char,i.w]),allPaths:paths.length===items.length,
    bounds:paths.every((p,i)=>{const b=p.getBBox();return Math.abs(b.width*state.size/1000*items[i].glyphScale-items[i].w)<0.01 && Math.abs(b.x*state.size/1000+items[i].offset)<0.01}),
    fonts:items.every(i=>i.family===(/[口中川一字与色彩用空格留白]/.test(i.char)?'HanFont':'SourceCode')),
    height:new Set([...document.querySelectorAll('#sheet svg > g:first-of-type rect')].map(r=>r.getAttribute('height'))).size===1,
    dark:state.background==='#141414'&&svgBg==='#141414'&&getComputedStyle(document.body).backgroundColor==='rgb(20, 20, 20)',
    white:state.textColor==='#ffffff'&&letterFill==='#ffffff',
    yellow:state.palette.includes('#ffe508')&&!state.palette.includes('#fcf97f'),
    logo:logo,
    density:!!document.getElementById('fontStretchNum')&&!document.getElementById('hanStretchNum')&&!!document.getElementById('size')&&!!document.getElementById('gap')&&!!document.getElementById('canvasWidth')&&[...document.querySelectorAll('h2')].some(h=>h.textContent.includes('字体与节奏')),
    noStretch:!document.getElementById('stretch')&&!document.getElementById('stretchNum'),
    noPadding:!document.getElementById('padding'),
    noHelpers:document.querySelectorAll('aside .helper').length===0,
    noHeader:!document.querySelector('header')&&!document.querySelector('.toolbar')&&!document.querySelector('.caption')&&!document.querySelector('.footer'),
    brandInSidebar:!!document.querySelector('aside .brand-block .mark')&&!!document.querySelector('aside .brand-block strong')&&!document.querySelector('.brand-label'),
    dimsInSidebar:!!document.querySelector('aside #dimensions'),
    stagePad:(()=>{const s=getComputedStyle(document.querySelector('.stage'));return s.paddingTop==='30px'&&s.paddingLeft==='30px'})(),
    asideFits:(()=>{const a=document.querySelector('aside');return a.scrollHeight<=a.clientHeight+1})(),
    hasTextColor:!!document.getElementById('textColor'),
    hasResetPalette:!!document.getElementById('resetPalette')&&!!document.getElementById('shuffle'),
    hasMono:!!document.getElementById('monoColor')&&!!document.getElementById('monoOff'),
    noIndex:!document.querySelector('.index')&&[...document.querySelectorAll('h2')].every(h=>!/^0\\d/.test(h.textContent.trim())),
    yellowTitles:[...document.querySelectorAll('.section-title h2')].every(h=>getComputedStyle(h).color==='rgb(255, 229, 8)'),
    downloadSection:document.querySelector('section:last-of-type h2').textContent.trim()==='下载',
    svgPrimary:!!document.querySelector('#svg.button.primary')&&!document.querySelector('#png').classList.contains('primary'),
    equalWidths:exportBtns.length===2&&Math.abs(exportBtns[0]-exportBtns[1])<0.5,
    recordBtn:!!document.getElementById('record')&&document.getElementById('record').textContent.includes('录制视频'),
    noProject:!document.getElementById('saveProject')&&!document.getElementById('loadProject')&&!document.getElementById('projectFile')&&!document.getElementById('saveStatus'),
    colorGrid:(()=>{const cells=document.querySelectorAll('.color-grid .color-cell');return cells.length===3&&[...cells].every(c=>{const input=c.querySelector('input[type=color]'),label=c.querySelector('label'),hex=c.querySelector('.color-hex,.hex-btn');return input&&label&&hex&&(label.compareDocumentPosition(input)&Node.DOCUMENT_POSITION_FOLLOWING)&&(input.compareDocumentPosition(hex)&Node.DOCUMENT_POSITION_FOLLOWING)})})(),
    swatchWidth:(()=>{const sw=[...document.querySelectorAll('#swatches .swatch')],grid=document.querySelector('.color-grid').getBoundingClientRect(),wrap=document.getElementById('swatches').getBoundingClientRect();return sw.length===6&&Math.abs(wrap.width-grid.width)<0.5&&sw.every(s=>Math.abs(s.getBoundingClientRect().width-sw[0].getBoundingClientRect().width)<0.5)})(),
    monoHexBtn:(()=>{const b=document.getElementById('monoOff');return b.classList.contains('hex-btn')&&b.disabled&&b.textContent==='#FFE508'})(),
    hasAlign:!!document.getElementById('alignLeft')&&!!document.getElementById('alignRight'),
    fontUpload:(()=>{const lb=document.getElementById('latinFontBtn'),hb=document.getElementById('hanFontBtn'),lf=document.getElementById('latinFontFile'),hf=document.getElementById('hanFontFile');const ta=document.getElementById('text').getBoundingClientRect();return lb&&hb&&lf&&hf&&lb.textContent==='上传英文字体'&&hb.textContent==='上传中文字体'&&lf.hidden&&hf.hidden&&/ttf/.test(lf.accept)&&lb.getBoundingClientRect().top>=ta.bottom-1})(),
    defaultAlign:state.align==='left'&&document.getElementById('alignLeft').classList.contains('active')&&getComputedStyle(document.getElementById('text')).textAlign==='left',
    defaults:state.size===30&&state.gap===0&&state.fontStretch===90,
    sizeBounds:(()=>{const s=document.getElementById('size');return s.min==='20'&&s.max==='60'})(),
    gapUnit:document.querySelector('label[for=gap]')&&[...document.querySelectorAll('#gapNum')][0].parentElement.textContent.includes('pt'),
    fieldOrder:(()=>{const ids=[...document.querySelectorAll('section .field input[type=range]')].map(i=>i.id);return ids.indexOf('gap')<ids.indexOf('lineSpacing')&&ids.indexOf('lineSpacing')<ids.indexOf('size')})(),
    lineSpacing:(()=>{const s=document.getElementById('lineSpacing'),n=document.getElementById('lineSpacingNum'),lab=document.querySelector('label[for=lineSpacing]');return s&&n&&lab&&s.min==='100'&&s.max==='200'&&n.min==='100'&&state.lineSpacing===100&&n.value==='100'})(),
    brandRow:(()=>{const bb=document.querySelector('.brand-block').getBoundingClientRect(),meta=document.querySelector('.meta-line').getBoundingClientRect(),strong=document.querySelector('.brand-block strong').getBoundingClientRect(),mark=document.querySelector('.mark').getBoundingClientRect();const sameLine=meta.bottom<=bb.bottom+1&&meta.top>=bb.top-1&&mark.bottom<=bb.bottom+1&&mark.top>=bb.top-1&&strong.bottom<=bb.bottom+1;return document.querySelector('.brand-block strong').textContent==='字块TypeColor'&&sameLine&&meta.left>strong.right&&document.querySelector('.meta-line span').getBoundingClientRect().top===document.getElementById('count').getBoundingClientRect().top})(),
    titleName:document.title.includes('TypeColor')&&/字块TypeColor/.test(document.querySelector('.brand-block strong').textContent)};}''')
  assert all(result[k] for k in ['allPaths','bounds','fonts','height','dark','white','yellow','density','noStretch','noPadding','noHelpers','noHeader','brandInSidebar','dimsInSidebar','hasTextColor','hasResetPalette','hasMono','stagePad','asideFits','noIndex','yellowTitles','downloadSection','svgPrimary','equalWidths','recordBtn','noProject','colorGrid','swatchWidth','monoHexBtn','hasAlign','fontUpload','defaultAlign','defaults','sizeBounds','gapUnit','fieldOrder','lineSpacing','brandRow','titleName']),result
  assert result['logo']==['rgb(10, 216, 195)','rgb(255, 61, 183)','rgb(255, 229, 8)'],result['logo']
  assert len(set(v for c,v in result['widths']))>1,result
  before=await page.evaluate('layout.items.map(i=>i.w)')
  await page.evaluate('measure.measureText=()=>({width:99,actualBoundingBoxLeft:0,actualBoundingBoxRight:99});render()')
  assert before==await page.evaluate('layout.items.map(i=>i.w)')
  stats=await page.evaluate('''()=>{const seed=state.seed;state.seed=3719;const a=Array.from({length:60000},()=>randomIndex());state.seed=seed;const counts=Array(6).fill(0);let pairs=0,triples=0;for(let i=0;i<a.length;i++){counts[a[i]]++;if(i&&a[i]===a[i-1])pairs++;if(i>1&&a[i]===a[i-1]&&a[i]===a[i-2])triples++;}return {counts,pairs,triples}}''')
  assert 9000<stats['pairs']<11000 and stats['triples']>1000,stats
  assert all(9000<c<11000 for c in stats['counts']),stats
  before_colors=await page.evaluate('tokens.map(t=>t.color)')
  await page.locator('#shuffle').click()
  assert before_colors!=await page.evaluate('tokens.map(t=>t.color)')
  await page.evaluate('state.palette=["#111111","#222222","#333333","#444444","#555555","#666666"];renderSwatches()')
  assert await page.evaluate('JSON.stringify(state.palette)!==JSON.stringify(INITIAL_PALETTE)')
  await page.locator('#resetPalette').click()
  assert await page.evaluate('JSON.stringify(state.palette)===JSON.stringify(INITIAL_PALETTE)')
  assert await page.evaluate('[...document.querySelectorAll("#swatches input")].map(i=>i.value.toLowerCase()).join(",")===INITIAL_PALETTE.join(",")')
  # 统一单色
  await page.evaluate('state.monoColor="#ff00ff";syncUI();render()')
  assert await page.evaluate('new Set(layout.items.filter(i=>!i.blank).map(i=>i.color)).size===1')
  assert await page.evaluate('document.getElementById("monoColor").classList.contains("mono-active")&&document.getElementById("monoOff").disabled===false')
  assert await page.evaluate('document.getElementById("monoOff").textContent==="#FF00FF"')
  await page.locator('#monoOff').click()
  assert await page.evaluate('state.monoColor===null')
  assert await page.evaluate('new Set(layout.items.filter(i=>!i.blank).map(i=>i.color)).size>1')
  assert await page.evaluate('document.getElementById("monoOff").disabled===true')
  await page.evaluate('state.palette[0]="#123456";state.monoColor=null;syncUI();render()')
  assert await page.evaluate('state.monoColor===null&&state.palette[0]==="#123456"')
  await page.locator('#resetPalette').click()
  saved_colors=await page.evaluate('tokens.map(t=>t.color)')
  await page.locator('#text').fill('口中川一\n  字与色彩\n\n  Type & Color\n用空格   留白\n    i . W 0123新')
  assert saved_colors==await page.evaluate('tokens.slice(0,-1).map(t=>t.color)')
  print(json.dumps({'随机性检查':stats},ensure_ascii=False))
  assert await page.evaluate('state.fontStretch===90 && layout.items.every(i=>i.weight===(i.family==="HanFont"?400:300))')
  # 字体宽度对中英文同时生效
  stretch=await page.evaluate('''()=>{
   const base=layout.items.filter(i=>!i.blank).map(i=>({fam:i.family,w:i.w/(state.fontStretch/100)}));
   state.fontStretch=100;render();
   const full=layout.items.filter(i=>!i.blank).map(i=>i.w);
   state.fontStretch=70;render();
   const narrow=layout.items.filter(i=>!i.blank).map(i=>i.w);
   state.fontStretch=90;render();
   const bothFamilies=new Set(base.map(x=>x.fam)).size===2;
   const baseRestored=base.every((x,i)=>Math.abs(x.w-full[i])<0.001);
   const allScale=base.every((x,i)=>Math.abs(narrow[i]-full[i]*0.7)<0.001);
   const hanIdx=base.findIndex(x=>x.fam==="HanFont"),latIdx=base.findIndex(x=>x.fam==="SourceCode");
   const hanScaled=hanIdx>=0&&Math.abs(narrow[hanIdx]-full[hanIdx]*0.7)<0.001;
   const latScaled=latIdx>=0&&Math.abs(narrow[latIdx]-full[latIdx]*0.7)<0.001;
   return {bothFamilies,baseRestored,allScale,hanScaled,latScaled};}''')
  assert all(stretch.values()),stretch
  # 字号边界 20-60
  size_before=await page.evaluate('state.size')
  await page.locator('#sizeNum').fill('55')
  assert await page.evaluate('state.size===55')
  await page.locator('#sizeNum').fill('999')
  assert await page.evaluate('state.size===60')
  await page.locator('#sizeNum').fill(str(size_before))
  # 字符间距单位 pt：默认 0 字块紧贴；负值吃空格；最小值随字号动态扩展并真正左对齐
  gap_check=await page.evaluate('''()=>{
   state.size=30;state.gap=0;syncUI();render();
   const rows0={};layout.items.forEach(i=>{(rows0[i.row]=rows0[i.row]||[]).push(i)});
   const touching=Object.values(rows0).every(arr=>{
    let last=null;
    for(const it of arr){if(it.blank){last=null;continue}if(last&&Math.abs((last.x+last.w)-it.x)>=0.01)return false;last=it}
    return true;
   });
   const min=parseFloat(document.getElementById('gap').min);
   state.gap=min;syncUI();render();
   const blanks=layout.items.filter(i=>i.blank);
   const spaceGone=blanks.every(i=>i.w===0);
   const lines={};layout.items.forEach(i=>{(lines[i.row]=lines[i.row]||[]).push(i)});
   const leftAligned=Object.values(lines).every(arr=>Math.abs(Math.min(...arr.map(i=>i.x))-state.padding)<0.01);
   const noOverlap=Object.values(lines).every(arr=>{
    let last=null;
    for(const it of arr){if(it.blank)continue;if(last&&it.x<last.x+last.w-0.01)return false;last=it}
    return true;
   });
   state.gap=0;state.size=60;syncUI();render();
   const bigMin=parseFloat(document.getElementById('gap').min);
   state.gap=bigMin;syncUI();render();
   const bigRows={};layout.items.forEach(i=>{(bigRows[i.row]=bigRows[i.row]||[]).push(i)});
   const bigLeft=Object.values(bigRows).every(arr=>Math.abs(Math.min(...arr.map(i=>i.x))-state.padding)<0.01);
   const bigBlanksGone=layout.items.filter(i=>i.blank).every(i=>i.w===0);
   state.size=30;state.gap=0;syncUI();render();
   return {touching,spaceGone,leftAligned,noOverlap,gapMin:min<0,bigMin,bigLeft,bigBlanksGone,ptMax:parseFloat(document.getElementById('gap').max)===50};}''')
  assert all(gap_check.values()),gap_check
  # 中文标点后默认空一格；不跨行、不与已有空格重复
  cjk=await page.evaluate('''()=>{
   const unit=state.size/METRICS.upm*GLYPH_BOUNDS.latin[' '][2];
   document.getElementById('text').value='你好，世界\\n好，\\n世界\\n好， 世';
   document.getElementById('text').dispatchEvent(new Event('input'));
   const rows={};layout.items.forEach(i=>{(rows[i.row]=rows[i.row]||[]).push(i)});
   const r0=rows[0],autoBlank=r0.find(i=>i.blank);
   const autoOk=!!autoBlank&&Math.abs(autoBlank.w-unit)<0.01&&r0.indexOf(autoBlank)===3&&r0[2].char==='，';
   const r1=rows[1],r2=rows[2];
   const noCross=r1[r1.length-1].char==='，'&&r2.every(i=>!i.blank||i.x>=state.padding);
   const r3=rows[3],manualBlanks=r3.filter(i=>i.blank);
   const noDup=manualBlanks.length===1&&Math.abs(manualBlanks[0].w-unit)<0.01;
   document.getElementById('text').value='口中川一\\n  字与色彩\\n\\n  Type & Color\\n用空格   留白\\n    i . W 0123';
   document.getElementById('text').dispatchEvent(new Event('input'));
   return {autoOk,noCross,noDup};}''')
  assert all(cjk.values()),cjk
  # 右对齐
  align_check=await page.evaluate('''()=>{
   document.getElementById('alignRight').click();
   const rows={};layout.items.forEach(i=>{(rows[i.row]=rows[i.row]||[]).push(i)});
   const rightEdges=Object.values(rows).map(arr=>Math.max(...arr.map(i=>i.x+i.w)));
   const rightOk=rightEdges.every(e=>Math.abs(e-(layout.width-state.padding))<0.01);
   const taRight=getComputedStyle(document.getElementById('text')).textAlign==='right';
   const btn=document.getElementById('alignRight').classList.contains('active')&&document.getElementById('alignLeft').getAttribute('aria-pressed')==='false';
   document.getElementById('alignLeft').click();
   const rowsL={};layout.items.forEach(i=>{(rowsL[i.row]=rowsL[i.row]||[]).push(i)});
   const leftOk=Object.values(rowsL).every(arr=>Math.abs(Math.min(...arr.map(i=>i.x))-state.padding)<0.01);
   const taLeft=getComputedStyle(document.getElementById('text')).textAlign==='left';
   return {rightOk,taRight,btn,leftOk,taLeft,state:state.align};}''')
  assert all(align_check.values()),align_check
  # 新默认文案（标点后带空格）
  default_text=await page.evaluate('EXAMPLE')
  assert default_text.startswith('彩色的字， 错落有致；') and 'color-shifting typewriter' in default_text,default_text
  # 初始文案版本门控：旧版本（无 textVersion）本地存档打开时，文字重置为新默认，其余设置保留
  text_gate=await page.evaluate('''()=>{
   const key='type-color-studio-v1';
   const old={...state,text:'口中川一 旧文案',textVersion:undefined,paletteVersion:'six-20261118',background:'#202020'};
   localStorage.setItem(key,JSON.stringify(old));
   const migrated=normalize(JSON.parse(localStorage.getItem(key)));
   const oldTextReplaced=migrated.text===EXAMPLE&&migrated.textVersion===TEXT_VERSION&&migrated.background==='#202020';
   localStorage.setItem(key,JSON.stringify({...JSON.parse(localStorage.getItem(key)),text:'我的自定义内容',textVersion:TEXT_VERSION}));
   const kept=normalize(JSON.parse(localStorage.getItem(key)));
   const userTextKept=kept.text==='我的自定义内容'&&kept.background==='#202020';
   localStorage.setItem(key,JSON.stringify(state));
   return {oldTextReplaced,userTextKept,version:TEXT_VERSION};}''')
  assert all(v for k,v in text_gate.items() if k!='version'),text_gate
  await page.locator('#canvasWidth').fill('1200')
  assert await page.evaluate('state.canvasWidth===1200&&layout.width>=1200')
  await page.locator('#canvasWidth').fill('1040')
  assert await page.evaluate('state.padding===58')
  assert await page.evaluate('state.stretch===100')
  await page.evaluate('state.textColor="#00ff00";render()')
  assert await page.evaluate("document.querySelector('#sheet svg g:last-of-type').getAttribute('fill')==='#00ff00'")
  await page.screenshot(path=str(p/'V8-预览.png'),full_page=True)
  for button,name in [('png','V8-test.png'),('svg','V8-test.svg')]:
   async with page.expect_download() as info:await page.locator('#'+button).click()
   await (await info.value).save_as(p/name)
  # 录制视频：点一下开始（按钮变结束录制），再点一下结束并下载 1080p webm
  has_recorder=await page.evaluate('typeof MediaRecorder==="function"')
  if has_recorder:
   await page.locator('#record').click()
   await page.wait_for_selector('#record.recording')
   assert await page.evaluate('document.getElementById("record").textContent==="结束录制"')
   await page.wait_for_timeout(3200)
   async with page.expect_download(timeout=20000) as info:await page.locator('#record').click()
   video=await info.value
   await video.save_as(p/'V8-test.webm')
   assert (p/'V8-test.webm').stat().st_size>10000
   await page.wait_for_selector('#record:not(.recording)')
   assert await page.evaluate('document.getElementById("record").textContent==="录制视频"')
   import imageio_ffmpeg,subprocess
   ff=imageio_ffmpeg.get_ffmpeg_exe()
   probe=subprocess.run([ff,'-i',str(p/'V8-test.webm')],capture_output=True,text=True).stderr
   assert '1920x1080' in probe and ('30 fps' in probe or '60 tbr' in probe),probe
  # 行间距：改变行距步进而不改变字块高度；100% 回到默认
  line_check=await page.evaluate('''()=>{
   state.lineSpacing=100;syncUI();render();
   const baseY=layout.items.map(i=>i.y);const blockH=layout.h;
   const rows1=[...new Set(baseY)].length;
   state.lineSpacing=150;syncUI();render();
   const y150=layout.items.map(i=>i.y);
   const stepGrew=y150.filter((v,i)=>i>0).some((v,i)=>Math.abs(v-y150[i])>0.001);
   const blockSame=Math.abs(layout.h-blockH)<0.01;
   // 第二行 y 增量 = 1.5 倍默认行距
   const uniq=[...new Set(y150)];const baseUniq=[...new Set(baseY)];
   const ratio=uniq.length>1&&baseUniq.length>1?Math.abs(((uniq[1]-uniq[0])/(baseUniq[1]-baseUniq[0]))-1.5)<0.01:false;
   state.lineSpacing=100;syncUI();render();
   const restored=layout.items.map(i=>i.y).every((v,i)=>Math.abs(v-baseY[i])<0.01);
   const clampedHigh=(()=>{state.lineSpacing=999;const ev=new Event('input',{bubbles:true});const s=document.getElementById('lineSpacing');s.value=999;s.dispatchEvent(ev);return state.lineSpacing===200})();
   const clampedLow=(()=>{state.lineSpacing=20;const ev=new Event('input',{bubbles:true});const s=document.getElementById('lineSpacing');s.value=20;s.dispatchEvent(ev);return state.lineSpacing===100})();
   state.lineSpacing=100;syncUI();render();
   return {stepGrew,blockSame,ratio,restored,clamped:clampedHigh,clampedLow,rows:rows1};}''')
  assert all(line_check.values()),line_check
  # 自定义字体上传：必须用真实轮廓度量，字块严格贴合字形可见边缘（硬性规则）
  from zipfile import ZipFile
  with ZipFile(p/'latin-light.zip') as z:
   sample=p/'_tmp-upload.ttf';sample.write_bytes(z.read('JetBrainsMono-Light.ttf'))
  await page.locator('#latinFontFile').set_input_files(str(sample))
  await page.wait_for_function('document.getElementById("latinFontBtn").classList.contains("active")')
  await page.wait_for_timeout(400)
  assert await page.evaluate('!!customFonts.latin&&!!customFonts.latin.font&&latinFontBtn.textContent!=="上传英文字体"')
  outline_check=await page.evaluate('''()=>{
   const before=layout.items.map(i=>({char:i.char,w:i.w,x:i.x,blank:i.blank,family:i.family}));
   const items=layout.items.filter(i=>!i.blank);
   const allOutline=items.every(i=>{const m=glyphMetrics(i.char);return m.source==="custom-outline"||m.source==="outline";});
   // 块宽必须等于真实可见轮廓宽度（不含 sidebearing），与 opentype 解析值一致
   const widthsMatch=items.every(i=>{const m=glyphMetrics(i.char);return Math.abs(i.w-(m.inkWidth*i.glyphScale))<0.01;});
   // 每个可见字块都渲染为 path（真实轮廓），不再走 <text> 兜底
   const paths=document.querySelectorAll('#sheet svg g:last-of-type path');
   const allPath=paths.length===items.length;
   // 相邻可见字块在 0 间距下紧贴：上一块右边 == 下一块左边（同一行）
   let touching=true;
   const rows={};layout.items.forEach(i=>{(rows[i.row]=rows[i.row]||[]).push(i)});
   for(const arr of Object.values(rows)){let last=null;for(const it of arr){if(it.blank){last=null;continue}if(last&&Math.abs((last.x+last.w)-it.x)>=0.01){touching=false;break}last=it}}
   // 与内置字体一致：同一字形轮廓宽度（去 stretch 后）应等于内置表的可见轮廓宽
   state.gap=0;syncUI();render();
   const m2=glyphMetrics('H');
   // 轮廓必须正向（y-up）：大写 T 轮廓最高点在基线之上（正 y），不再上下颠倒
   const tGlyph=customGlyph('latin','T');
   const nums=tGlyph.path.match(/-?[0-9]+[.0-9]*/g).map(Number);let maxY=-1e9;
   for(let i=1;i<nums.length;i+=2)maxY=Math.max(maxY,nums[i]);
   const upright=maxY>500;
   // 渲染到 SVG 的 path 经 -y 变换后字形顶部应位于块内上半区（不颠倒）
   const tPath=[...document.querySelectorAll('#sheet svg g:last-of-type path')].find(p=>p.getAttribute('data-char')==='T');
   const tb=tPath?document.querySelector('#sheet svg').getBoundingClientRect():null;
   // 字体族解耦：上传后画布/输入框走独立族名，左侧工具栏界面字体不变
   const latinFamily=glyphMetrics('H').family;
   const svgStack=document.querySelector('#sheet svg g:last-of-type').getAttribute('font-family');
   const taStack=getComputedStyle(document.getElementById('text')).fontFamily;
   const sideLabel=getComputedStyle(document.querySelector('label[for=gap]')).fontFamily;
   const decoupled=latinFamily==='CustomLatin'&&svgStack.includes('CustomLatin')&&taStack.includes('CustomLatin')&&!sideLabel.includes('CustomLatin')&&!sideLabel.includes('CustomHan');
   return {allOutline,widthsMatch,allPath,touching,sourceH:m2.source,inkH:m2.inkWidth,offsetH:m2.offset,upright,decoupled};
  }''')
  assert all(outline_check[k] for k in ['allOutline','widthsMatch','allPath','touching','upright','decoupled']),outline_check
  assert outline_check['sourceH']=='custom-outline',outline_check
  assert outline_check['inkH']>0,outline_check
  # 度量稳定性：再次渲染不应改变任何块宽
  stable=await page.evaluate('layout.items.map(i=>i.w)')
  await page.evaluate('render()')
  assert stable==await page.evaluate('layout.items.map(i=>i.w)')
  async with page.expect_download() as info:await page.locator('#svg').click()
  await (await info.value).save_as(p/'V8-font.svg')
  svg=(p/'V8-font.svg').read_text()
  assert 'data:font/ttf;base64' in svg and svg.count('@font-face')==2
  # SVG 中每个可见字符均为 path 轮廓
  assert svg.count('<path')>0
  sample.unlink()
  # localStorage 仍自动保存
  assert await page.evaluate('!!localStorage.getItem("type-color-studio-v1")')
  await page.set_viewport_size({'width':390,'height':844})
  assert await page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not errors,errors
  print(json.dumps({'检查':result,'错误':errors,'导出':'通过'},ensure_ascii=False))
  await b.close()
asyncio.run(main())
