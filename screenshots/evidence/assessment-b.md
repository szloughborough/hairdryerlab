# Assessment B — 独立技术审计

Target: `H:/codex/hairdryingnote/site/src`；静态产物 `site/dist`，http://127.0.0.1:4321。只读评审，未读 Assessment A 或主代理诊断。阅读 Impeccable 4.13.8 audit.md / critique.md；2026-12-12。

## 五维评分

|维度|0–4|依据与限制|
|---|---:|---|
|Accessibility|2|可见 focus、语义导航、alt、菜单 expanded 都存在；表头 1:1 和 CTA 3.4:1 对比度明显失败。未做屏幕阅读器或完整 WCAG 认证。|
|Performance|3|静态 HTML，CSS 21,783+10,881 bytes；两款预载 Latin 字体约73KB；非首屏图片 lazy、尺寸已声明。生产构建会加载 GA4/Clarity。未跑 Lighthouse、节流、现场 CWV，不能声称性能达标。|
|Theming|3|核心色彩、间距、宽度、圆角集中 token；少量 evidence/badge 颜色硬编码。产品无暗色切换承诺，不将缺暗色本身算缺陷。对比度 token 组合需修正。|
|Responsive|2|四页在1440/768/390完成实际 Chromium viewport 检查；手机 header 三行链接、操作高度25/27px，文章有约12px微溢出；表格局部可滚。未合成 touch、未测物理设备或200%文本缩放。|
|Implementation Integrity|2|产品、价格、来源和披露体系具体；Search 是无行为控件，首页 testing 承诺与未实测说明矛盾。|
|Total|12/20|Acceptable，显著问题需处理。|

## 检查与原始证据

- 实际执行 `scripts/impeccable.cmd detect --json site/src`。原始 JSON: `screenshots/evidence/detector-b-source.json`。9条 warning：overused-font 6、side-tab 2、border-accent-on-rounded 1。不是9个用户缺陷，字体声明重复计算。
- 独立 ego-browser taskspace 4、p1。默认 sandbox bootstrap 失败，批准的 escalated 运行成功。mutable preflight 实际设置 document.title 并 append script，返回 mutable=true。没有修改 HTML entry。
- live-server 8400 PID37728；在 `/`、`/best-hair-dryers/`、`/comparisons/laifen-vs-dyson/`、`/how-we-test/` 四页注入 detect.js，标题标记 `[Human]`；每页等待2.5s。overlay banner 在截图与快照中可见，检测确实运行。ego 无 `tab.dev.logs`，通过暂存的 console.log wrapper 捕获 detector 输出；没有采集完整未过滤浏览器控制台，因此不能宣称无其他控制台错误。
- 各页初次注入 detector console 条目分别10、42、32、20，共104条，不等于独立缺陷。日志在各宽度记录中重复引用，不可加总。检测是在该页进入时的当前宽度执行；后续 viewport 截图和 DOM 尺寸均逐宽度实际采集，但没有逐宽度重跑 detector。
- `b/browser-measurements.json`：四页×1440/768/390尺寸、header控件、CTA样式、表格、图片、console。12张对应截图在 `b/`。`b/interactions.json`：Search/Menu/表头/资源实测。
- `live-server stop --keep-inject` 返回 `Stopped live server on port 8400.`；结束 taskspace4 `finish({keep:[]})`，自己的浏览器已关闭；4321未停止。没有写生产代码或注入entry。脚本/JSON/截图作为证据保留，无临时meta/body文件。
- 无 `.impeccable/critique/ignore.md`。父代理负责 slug、快照与综合报告，B未另写历史快照。

## 已验证问题

### B1 · P1 · 表头文字和背景同色，关键比较信息不可读

位置：`site/src/styles/global.css:170` 的全局 th 背景 navy；`:546` `.cmp-table thead th` 又把文字设为 navy；`site/src/plugins/rehype-brand-components.mjs:149` 给所有 Markdown 表格加此类。方法页实际前5个th计算值均为 rgb(24,49,83) 文字 / 同色背景，1.00:1；overlay报告 and22 more。影响所有走该类的表格，包括方法、购买、比较页，读者无法理解价格/参数列，直接损害比较和证据透明度。WCAG1.4.3。修复为 navy底/白字，或浅底/navy字；同时确认 tbody th继承背景不会导致低对比。建议 `$impeccable harden`。注意 `method-table-390.png` 因 smooth scroll 尚未完成仍停留首屏，不是表头截图证据；结论来自计算样式+detector+源码，不能把该图当视觉表头证据。

### B2 · P1 · 所有主CTA白字珊瑚底仅3.4:1

位置：`site/src/styles/global.css:324`；首页 `site/src/pages/index.astro:144` 及 AffiliateCTA `site/src/components/AffiliateCTA.astro:20`。实际15px/600，不属于大文字，需4.5:1。overlay报白色#fff / #e85d4a 3.4:1，`home-390.png`可见。读者识别主行动和价格入口困难。WCAG1.4.3。用更深可达4.5的CTA背景或合格深色文字 token；不能靠增粗把15px归为大字。建议 `$impeccable colorize`。

### B3 · P1 · 小号次级文字在冰蓝/浅灰底不足4.5:1

位置：`site/src/styles/global.css:17` secondary #66727A 与ice #EAF3F7；例如方法区 `:570`、tile blurb `:596`、evidence claim `:408` 等组合。overlay在四页报告4.4:1（ice与#F1F3F4均出现）；不是所有secondary文字都失败，白底组合不应一并判错。妨碍读者读取证据等级、方法和卡片说明。WCAG1.4.3。给有色表面定义更深 muted token并逐组合验证。建议 `$impeccable colorize`。

### B4 · P1 · 全站Search按钮无任何搜索行为

位置：`site/src/components/Header.astro:34`，script `:39`起只绑定Menu。手机实际 click Search前后snapshot完全一致（interactions.json searchUnchanged=true），无输入框、导航、结果或状态。键盘用户也得到一个可聚焦但无用操作。用户无法通过站内搜索找到型号/问题。修复为真实可访问搜索流程，或在具备功能前移除该按钮。建议 `$impeccable harden`。

### B5 · P2 · 390px header挤压为三行方法链接

位置：`site/src/styles/global.css:82` inner gap32/padding24、`:100` actions，以及Header结构。实际390 emulation的可用布局宽375；logo92×26、Menu63×27、How We Test40×83.56，Search55.5×25，header约108px高。`home-390.png`及无overlay `method-table-390.png`清楚显示How/We/Test三行；占用阅读首屏，logo也被压缩。修复手机布局：单行品牌+44px菜单，把搜索/方法移入展开导航或合理换行；在320/390/768验证。44×44是推荐目标，当前Menu27px、Search25px仍≥24px；不能据此认定WCAG2.5.8失败，空间例外也要逐个判断。建议 `$impeccable adapt`。

### B6 · P2 · 首页自称基于testing，和未完成bench testing矛盾

位置：`site/src/pages/index.astro:141` “Based on testing, not hype.”；`:193` “Tested & Compared”；`:116`、`:197`、`:209` 又明确未完成测试。实际首页首屏快照验证前者、方法页验证尚未实测。用户可能把评论分析当作实测，影响购买信任。改成review research / analysed Canadian owner reviews等准确首屏承诺，保留未来实测计划。建议 `$impeccable clarify`。

### B7 · P2 · 手机菜单Escape不关闭

位置：`site/src/components/Header.astro:42`只有click toggle。实测点击Menu展开 expanded=true/display=block，按Escape后仍true。不是原生dialog，不能自动宣称违反某个WCAG条款；但键盘用户关闭全宽覆盖导航缺少常见捷径。补Escape关闭并归还焦点到Menu，可同时处理菜单外点击。建议 `$impeccable harden`。

## Detector verification / false positives / 未提升为问题

- overused-font六条：Inter确实存在，但两条是latin/ext @font-face定义，另四条是同一体系的使用位置；这是品牌指定字体，不是可验证功能缺陷，不建议只因流行就替换。
- side-tab两条及rounded-top-border一条：源码确实存在；Lab/product-card样式具有语义，不能把装饰偏好升为技术错误。不计入上述7项。
- browser kicker、straggler、unbalanced-heading多条是排版审美信号；随viewport会变，未单独计P3。交给独立A判设计影响。
- 初次图片测量包含一个尚未加载的元素，不能当broken-image。后续方法页无overlay加载完成时broken=[]；没把这点列缺陷。
- 四页document scrollWidth在1440/768均1425/753，符合滚动条；手机home/method375、best/compare387，后两页较clientWidth375多12px，轻微overflow定位未完成，因此记作待验证，不另计缺陷。
- 方法页10个表格中4个在390需要横滚，最大541px对327px。容器tabIndex=-1；现代Chromium可能自动使scroll container可聚焦，未实测键盘横滚，不直接宣称不可操作。真实touch手势未测。
- 未测试出站Amazon购买，以免执行购买任务；链接有target blank与 sponsored nofollow noopener，href含真实merchant路径，内部主CTA目标存在。未验证佣金映射正确性。
- 来源显示smooth scroll且无reduced-motion规则；仅作为待验证项，未声称违反WCAG。没有动画性能实测。

## 正向结果与建议顺序

静态产物轻量、字体本地托管、图片尺寸和lazy loading、多断点、可见focus、语义table scope/导航、透明未实测说明和商业披露均值得保留。先修表头/CTA/证据文字对比与Search（B1–B4），再调整header与testing文案，补菜单关闭。推荐 harden → colorize → adapt → clarify → polish。计数：P0=0、P1=4、P2=3、P3=0。

Questions skipped: delegated run
