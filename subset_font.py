#!/usr/bin/env python3
"""从官方思源黑体（Noto Sans CJK SC，OFL 1.1）生成构建用的中文字体子集。

用法：
  1. 下载官方 OTF 到本目录：
     curl -L -o NotoSansCJKsc-Regular.otf \
       https://github.com/notofonts/noto-cjk/raw/main/Sans/OTF/SimplifiedChinese/NotoSansCJKsc-Regular.otf
  2. python subset_font.py [可选：含目标字符集的字体文件]
     - 不传参数：默认覆盖 CJK 统一表意区 + 常用全角/中文标点
     - 传入另一个字体路径：按该字体的 cmap 码点裁剪
  3. 将产物打包为构建所需的 ../han-source-sans.zip（成员名 SourceHanSansSC-Regular.otf）
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options

work = Path(__file__).resolve().parent
src_path = work / 'NotoSansCJKsc-Regular.otf'
if not src_path.exists():
    raise SystemExit('缺少 NotoSansCJKsc-Regular.otf，请先按脚本顶部说明下载。')

# 1) 目标码点
if len(sys.argv) > 1 and Path(sys.argv[1]).exists():
    target_cps = set(TTFont(sys.argv[1]).getBestCmap().keys())
    print('按参考字体裁剪，目标码点：', len(target_cps))
else:
    target_cps = (set(range(0x3000, 0x303F + 1))      # CJK 标点
                  | set(range(0xFF00, 0xFFEF + 1))    # 全角 ASCII/标点
                  | set(range(0x4E00, 0x9FFF + 1)))   # CJK 统一表意
    print('默认字符集，目标码点：', len(target_cps))

# 2) 读取思源黑并求交集
src = TTFont(str(src_path))
src_cps = set(src.getBestCmap().keys())
keep = sorted(target_cps & src_cps)
missing = sorted(target_cps - src_cps)
print('思源黑可用码点：', len(src_cps), '| 保留：', len(keep), '| 未覆盖：', len(missing))

# 3) 子集化（保留 CFF；build.py 会再做 CFF->glyf 与 woff2 转换）
opt = Options()
opt.glyph_names = True
opt.recalc_bounds = True
opt.notdef_outline = True
opt.name_IDs = ['*']
opt.name_legacy = True
opt.name_languages = ['*']
opt.layout_features = ['*']
opt.drop_tables = []
ss = Subsetter(options=opt)
ss.populate(unicodes=keep)
ss.subset(src)

out = work / 'SourceHanSansSC-Regular-subset.otf'
src.save(str(out))
chk = TTFont(str(out))
print('已生成：', out.name, round(out.stat().st_size / 1024 / 1024, 2), 'MB',
      '| 含 CFF：', 'CFF ' in chk, '| 字形：', len(chk.getGlyphOrder()),
      '| cmap：', len(chk.getBestCmap()))
