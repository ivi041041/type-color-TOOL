# 字体版权声明（NOTICE）

本仓库内两款字体均为开源字体，可自由使用、内嵌与再分发，各有对应许可证要求。

## 1. 思源黑体 Source Han Sans SC（中文，内置主字体）

- 仓库内 `han-source-sans.zip`（`SourceHanSansSC-Regular.otf`）为思源黑体简体中文 Regular 的**子集版**，由 Adobe 与 Google 联合发布、Google 侧以 Noto Sans CJK SC 名义分发，二者同源同字形
- 许可：SIL Open Font License, Version 1.1（OFL-1.1）
- 子集说明：按上一版中文字体的字符集裁剪，覆盖约 1 万个常用汉字与标点；未被子集覆盖的罕用字会退化为系统字体度量
- 权利：可自由使用、内嵌、再分发与修改；修改后不得继续使用保留字体名，字体本身不得单独售卖
- 完整字体与许可证文本：https://github.com/notofonts/noto-cjk ；OFL 全文：https://scripts.sil.org/OFL
- 重新生成子集：见 `_fontwork/subset_font.py`（从官方 Noto Sans CJK SC 按目标字符集裁剪）

## 2. JetBrains Mono（拉丁字体）

- 来源：`latin-light.zip`（JetBrainsMono-Light.ttf）
- 许可：SIL Open Font License, Version 1.1（OFL-1.1）
- 权利：可自由使用、内嵌、再分发与修改，修改后不得继续使用保留字体名，字体本身不得单独售卖
- 完整许可证文本：https://scripts.sil.org/OFL

## 替换字体的方法

1. 将新字体（.otf/.ttf）打包为 zip，替换 `han-source-sans.zip`（中文）或 `latin-light.zip`（拉丁），并保证其中文件名与 `build.py` 的 `font_sources` 配置一致
2. 运行 `python build.py` 重新生成 `index.html` 与 `字块-思源黑.html`
3. 替换为商业或其他许可字体时，请自行确认你持有相应授权
