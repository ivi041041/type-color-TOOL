# 字块TypeColor

单文件、纯离线的浏览器文字排版工具。每个非空格字符渲染为独立彩色矩形色块，空格只占位不显色，保留手动换行与连续空格，适合做海报字阵、封面标题和实验性文字视觉。

![预览](preview.png)

## 特性

- **逐字成块（硬性规则）**：无论内置还是上传字体，每个可见字块的宽度都严格等于该字形的真实可见轮廓宽度（去除左右 sidebearing），块边缘与轮廓边缘对齐，不使用含边距的字宽；上传 TTF / OTF / WOFF 时由内嵌的 opentype.js 直接解析轮廓实现，WOFF2 因无法离线解析会明确提示并退化为浏览器度量
- **双字体**：英文 JetBrains Mono Light，中文思源黑体 Source Han Sans SC（= Noto Sans CJK SC，均为 OFL 1.1 开源字体）；「字体宽度」对中英文统一横向缩放（60–100%，默认 90%）
- **自定义字体**：输入区下方可上传 TTF / OTF / WOFF / WOFF2 分别替换英文或中文字体，TTF / OTF / WOFF 走真实轮廓管线，字形正向显示、字块严格贴合字形左右边缘并自动适配间距与对齐；上传字体使用独立族名（CustomLatin / CustomHan），只作用于输入框与画布，左侧工具栏界面字体保持不变，SVG 导出会内嵌所选字体（仅本次打开有效，刷新恢复默认）
- **随机六色**：种子化随机配色，可重新随机、编辑色槽、一键恢复默认六色、统一单色 / 恢复彩色
- **节奏控制**：字符间距（pt 单位，默认 0，支持负值；负值按空格数等比压缩、只压缩空格、字块绝不重叠，最小值随字号动态扩展保证任意字号都能归零缩进）、行间距（60–200%，默认 100%，只改行距步进而不改变字块高度）、字号（20–60px，默认 30）、字体宽度、画布宽度
- **中文排版**：中文标点后自动补一个标准空格（不跨行、不与已有空格重复）
- **离线运行**：字体以 WOFF2 内嵌，字形数据 gzip 预压缩，双击单个 HTML 即可使用，无任何网络依赖
- **自动保存**：配置静默写入 localStorage
- **导出**：SVG（矢量，黄色主按钮，与 PNG 等宽）、PNG（位图，2× 分辨率）与 1080P WebM 视频录制（点击开始 / 再点结束，字块逐块显现），效果与画布一致

## 快速开始

直接下载仓库内的 `index.html`，双击用新版 Chrome、Edge 或 Safari 打开即可，无需安装、无需联网。所有数据仅保存在本机浏览器。

## 目录结构

```
├── index.html                  # 构建产物，可直接双击使用
├── 字块-思源黑.html              # 同一产物的中文名版本
├── studio.template.html        # 源模板，含 __FONT__ 等占位符
├── build.py                    # 字形抽取 + 字体子集化 + 单文件打包脚本
├── vendor/opentype.min.js      # opentype.js（MIT），用于上传字体的真实轮廓解析，构建时内嵌
├── test_v8.py                  # Playwright 端到端测试
├── han-source-sans.zip         # 思源黑体 SC 子集（OFL 1.1，见 NOTICE.md）
├── latin-light.zip             # JetBrains Mono Light 源字体（OFL 1.1）
├── _fontwork/                  # 思源黑子集的生成脚本与原始子集 OTF
├── .gitattributes              # 大文件走 Git LFS 的跟踪规则
├── LICENSE                     # 代码许可（MIT，不含字体）
├── NOTICE.md                   # 字体版权声明
└── preview.png
```

## 重新构建

依赖 Python 3 与 fontTools：

```bash
pip install fonttools brotli
python build.py
```

脚本会从字体包抽取字形轮廓与边界、CFF 转 glyf、woff2 子集化并以 base64 内嵌，输出 `index.html` 与 `字块-思源黑.html`。

## 测试

```bash
pip install playwright && playwright install chromium
python test_v8.py
```

测试覆盖布局度量、pt 间距语义与大字号极限左对齐、行间距行距步进、中文标点自动空格、字体宽度中英双字体缩放、左右对齐切换、随机配色分布、单色/彩色切换、PNG/SVG 等宽按钮、1080P 视频录制、自定义字体上传后必须走真实轮廓且字形正向、字块严格贴合字形边缘、上传字体与工具栏界面字体解耦、移动端无横向溢出与运行时报错检查。

## 字体许可与第三方组件

- 思源黑体 Source Han Sans SC（= Noto Sans CJK SC）依据 SIL Open Font License 1.1 分发，仓库内为按常用字符集裁剪的子集
- JetBrains Mono 依据 SIL Open Font License 1.1 分发
- 两款字体均可自由再分发，详细条款与替换方法见 [NOTICE.md](NOTICE.md)
- [opentype.js](https://github.com/opentypejs/opentype.js) 依据 MIT 许可分发（见 `vendor/opentype.LICENSE`），仅在本地解析你上传的字体，不发起任何网络请求

## 数据与隐私

所有文字与配置只保存在本机浏览器（localStorage）中，工具不发起任何网络请求。
