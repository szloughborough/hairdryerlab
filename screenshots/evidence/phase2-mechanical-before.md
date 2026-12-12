# Phase 2 — 独立机械布局评估（B）

只读，未查看A建议。已阅读Impeccable4.13.8 reference/layout.md。

实际命令：`impeccable.cmd detect --json --scope layout site/src`。
原始输出：`phase2-layout-before.json`，内容 `[]`。这只说明该scope的detector没有发现静态模式，不能证明布局、层级、密度或overflow良好。

## 390页级溢出CSS根因

主要确定性根因是正文where-to-buy产品卡中的列最小尺寸冲突：

- `site/src/styles/global.css:372` `.pick`使用`140px 1fr`；`:386`手机仍保持`92px 1fr`而非单列，gap12。
- `.pick`padding16+border1共34px；`site/src/styles/global.css:310` `.price-box`固定`min-width:240px`；`ProductPick.astro`把它放进第二列`.pick-body`。
- 所以该卡最小内容需求为92+12+240+34=378px，而390 emulation的滚动条后clientWidth375、外层padding48使卡可用宽327px。`1fr`轨道的默认auto最小尺寸被240px子元素撑大；`.pick-body`没有`min-width:0`，PriceBox也不允许收缩。
- 已有B实测显示home/method scrollWidth375，而包含ProductPick的best与compare达到387；该组件拓扑完全符合“只有商业页溢出”的分布。上述378是内容需求推导，不是新测得的卡宽，387是Phase1实测文档scrollWidth。

建议先从结构消除：手机将where-to-buy产品卡单列；或允许第二列`minmax(0,1fr)`、`.pick-body{min-width:0}`，并把price-box `min-width:0;max-width:100%`、CTA support可换行一起处理。只加body overflow-x:hidden会掩盖价格/CTA被截断，不是修复。改完需对长产品名、价格核对日期、pending retailer文案一起实测。

## 其他静态布局风险

- `global.css:233` lab-test value nowrap，与label+gap16并列；长标签/“Not yet tested”会迫使窄宽度文本极端换行。可在窄容器改为上下行或让value可换行，保留数值对齐优先级。
- Header32px gap与action组三行挤压：Phase1已测How We Test仅40.16px宽、83.56px高（390）。应该减少同时出现的操作并结构性折叠，而不是继续缩小字体。
- 表格局部overflow容器是正确方向，不能把表格自然宽度一概视为页级overflow。需分别断言document scrollWidth<=clientWidth、table-scroll.scrollWidth可大于clientWidth。
- 评审未改生产或启动新浏览器；等待最终预览URL再开展独立终审B。
