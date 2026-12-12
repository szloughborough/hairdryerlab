# Phase 2 独立终审 B

只读技术审查，未看A报告；目标site/src与http://127.0.0.1:4321，2026-12-12。没有部署或改生产代码。

## 结论与评分

|维度|Before|After|依据|
|---|---:|---:|---|
|Accessibility|2|3|原表头、CTA、辅助文字对比度已修复；Search/菜单有状态与Escape回焦；320无名Search在本轮发现后由主代理修复并已复验。保留11px历史评分小字。未做屏幕阅读器全面认证。|
|Performance|3|3|静态站和本地字体，最终共享CSS45,223 bytes。roster所有产品图eager，页面较长，仍有优化余地；未跑节流Lighthouse或实地CWV，不能保证真实性能。|
|Theming|3|3|新ink/wash/action/muted体系一致，关键组合达AA；旧global与workbench两套token及若干硬编码共存。无暗色承诺，不算缺暗色为缺陷。|
|Responsive|2|3|四页×1440/768/390/320均document scrollWidth=clientWidth；200%文本压力测试四页也无页级横滚；局部表格可滚。未测试真实touch手势、物理设备。|
|Implementation integrity|2|4|Search真实索引、筛选空结果/Reset、目录查询均实际工作；首屏明确评论研究与尚未实测，价格/评分注明历史数据。|
|Total|12/20|16/20|Good，增加4分。不是完整WCAG或性能认证。|

本轮最终未发现未解决P0/P1；保留P2一项，P3零项。

## Before逐项复核

- B1 表头1:1：fixed。实际thead th为白字#fff/深绿#203B35；对比约12.1:1。blank corner cell是表格结构，不算不可见列标题。
- B2 主CTA3.4:1：fixed。实际13px CTA白字/#963E47为6.83:1，符合小文字AA。
- B3 muted有色底4.4:1：fixed。实际#52645C，白底约6.2:1，wash#EDF4EF约5.6:1；四页overlay无low-contrast。
- B4 Search零行为：fixed。320实际打开后焦点进入search-query；Laifen得4页，随机字符串得明确无匹配；Escape关闭且焦点返回search-control。
- B5 手机header三行方法链接：fixed。390截图品牌/Menu/Search单行；方法链接已移入主导航。320 icon-only Search有名（后述回归已解决）。控件min-height44px。44是推荐，WCAG2.5.8是24px加例外，不能混称。
- B6 testing事实矛盾：fixed。首页实际为Research first / No invented tests，以及Bench testing is not yet complete；旧首屏claim已消失。
- B7 Menu Escape：fixed。实测expanded=false，焦点回menu-control。
- 额外商业页12px overflow：fixed。手机与320实际都scroll=client，ProductPick已minmax(0,1fr)、price-box取消240px最小宽。

## 最终仍存问题

### B8 · P2 · 首页历史评分脚注11px偏小

位置`site/src/styles/workbench.css` `.home-product-info>.home-product-rating {font-size:11px!important}`（约210行），首页三个产品的Amazon评分来源/日期说明。overlay在320逐条报3个tiny-text，源样式与实际测量吻合。它是重要的第三方历史数据限定，过小使读者更难区分Amazon评分和编辑实测。没有WCAG“最小字号”条款，不宣称AA失败。将其提高到12–13px并保留当前muted对比；建议 `$impeccable typeset`，最后 `$impeccable polish`。

## 本轮发现后修复的回归

320时Search按钮只有aria-hidden SVG，span在<=370被display:none而无aria-label，首轮snapshot是无名button（WCAG4.1.2/P1）。已即时通知主代理；主代理补aria-label并重建。round9实际320snapshot显示button "Search"，随后真实搜索和Escape验证通过。最终不计开放P1。最终detector遵照要求只跑一次，发生于此无标签小修之前；没有为这一行重复source检测。

## 机械检测与overlay归因

- 实际运行一次 `detect --json --changed`，原始 `screenshots/after/detector-changed.json`：3条side-tab warning。没有再跑全source检测。
- global.css:180 blockquote、:513旧product-hero侧边线确实存在；是遗留/语义装饰信号，最终新主组件不都用这些旧类，不算功能问题。
- workbench.css:157 border-left-width:1px是将旧组件3px accent降为普通边框的修正，并非新增侧边tab，属上下文误报。三条均不提升为独立缺陷。
- 独立ego taskspace7/p1，mutable preflight实际改title并append script返回true。live-server8400 PID7380，四页各注入detect.js等待2.5s，在320采集console；detect确实运行。`overlay-visible.png`及snapshot的STRAGGLER标签证明可见overlay，不仅是script加载。测量JSON的`overlay:false`是错误地用`[id*=impeccable]`探测命名，不能当成注入失败。
- browser console主要straggler/unbalanced-heading，首页3条tiny-text；无low-contrast。style类审美信号不直接当技术缺陷。console用临时log/warn/error wrapper采集，不是完整DevTools控制台，不宣称全站无其他console错误。
- 注入在每页320下做，1440/768/390是独立截图与DOM尺寸检查，不是逐宽度detector重复运行。没有CSP阻止或detector-core-unavailable信号。
- `live-server stop --keep-inject`返回Stopped live server on port8400；taskspace7 finish({keep:[]})完成；4321未停，entry未改，自己的浏览器已关闭。无临时body/meta文件。证据脚本保留。

## 交互与响应证据

- `b/measurements.json`：四页×四宽度，client分别1425/753/375/305，scroll均相等。16张viewport图在b。CTA、辅助文字、表头计算值也在JSON。
- `b/search-tests.json`：Laifen4、无匹配文案、Escape隐藏/回焦、Menu关闭/回焦。
- `b/filter-tests.json`：Under100+dreame =>0 models与empty可见；键盘Reset恢复6；reviews目录Laifen=>1、随机=>0且empty、清空=>10。
- Reset第一次自动点击时因当前滚动位置被sticky header遮挡，工具返回pointer intercepted；没有盲目强制点击。随后键盘focus+Enter成功。不能由自动滚动失误推断控件本身不可点击。
- `b/text200.json`及text200-*.png：768下将所有元素“原计算字号×2”施加临时inline样式（模拟文本放大，非浏览器原生zoom），四页scroll仍753/client753；已视觉检查首页，层级和操作未截断。没有对所有页全长逐像素保证，也没把CSS文本压力测试冒充原生200%zoom认证。
- native touch、屏幕阅读器、网络失败搜索恢复、完整tab traversal/200%原生zoom尚未验证。多轮脚本遇到ambiguous data-brand选择器、brand大小写和一次navigation context失效，均修正工具输入后在同space继续，不计产品失败。

## 正向与后续

保留真实可用的search与filter、无JS隐藏增强控件策略、局部可滚表格、明确未实测边界、历史价格说明、可见focus、skip link、reduced-motion和forced-colors覆盖。建议只处理B8字号并最后polish；性能评分留在3，需有节流/现场数据后才能提高。

Questions skipped: delegated run

## Verdict Pass — 两项定点复核

主代理完成收尾后，仅复核字号与图片loading，未重跑detect或开展完整新审计，未读取A报告。源码与最新4321实际DOM一致：

- `workbench.css:212` 首页三个 `.home-product-rating` 实际计算字号全部13px。B8已修复，开放P2由1降为0。
- `ProductRoster.astro:22` 第一张eager，之后五张均lazy；best页最终产物全部图计eager1/lazy12。此前评分表“roster所有产品图eager”描述的是较早被审版本，现已失效。修正为首图优先、其余lazy；性能仍3/4，因为没有节流/CWV证据，不能仅凭该修复升4。
- 证据 `b/verdict-pass.json`。独立临时space11已finish关闭；4321未停，无生产修改。未在此次定点复核中验证其他新增布局调整，不将其写成已复验。

最终B verdict：**PASS，开放P0/P1/P2=0，评分保持16/20**；仍有前述覆盖范围限制。
