# Design QA — 基线记录与后续验收

## 本阶段状态

2026-12-12，基线 a003c47。检查服务为 `python -m http.server 4321 --bind 127.0.0.1 --directory site/dist`，使用仓库已提交产物，不重新构建、不改线上。前序逐文件对比：64文件中19静态文件字节一致、45 HTML排除Cloudflare beacon后与线上一致。因此before截图代表当前部署产物；本轮没有验证重新构建src会得到完全相同dist。

Impeccable4.13.8已实际加载context、init、document、critique、critique-rubric、audit以及new-work/new-work-world的相关指令；执行了init访谈并写PRODUCT、document现状提取、独立A/B critique与detector技术audit。本阶段用户要求止于方案，因此不调用world锁定、不生成实施代码、不执行全站polish。工作流buildPath与目标视觉命名留到方向批准后确认，不私自保存默认值。

## 浏览器与覆盖范围

Ego Lite Chromium。before视口1440×1000、768×1024、390×844；为桌面Chromium CSS视口仿真，mobile:false，deviceScaleFactor1。不是手机硬件、不是触控模拟。Windows滚动条使内容clientWidth通常比视口少15px，不应把1425/753/375本身当溢出。

12个代表页面×3视口＝36张完整页面PNG，文件名`{template}-{width}.png`。详情、实际高度与图片状态见 `screenshots/before/manifest.json`。长页面采用CDP Page.captureScreenshot每2000px捕获，按原y无缩放拼接，完整保留页面；分片留在evidence/tiles。截图时等待字体与图片加载（每图有超时边界），非性能测速。固定Header只在页面顶部出现，捕获不改变生产DOM。若manifest记录图片未加载，只能说明该次环境状态，不能断言永久坏图。

|模板/内容角色|代表路由|文件前缀|
|---|---|---|
|首页|`/`|home|
|多产品榜单|`/best-hair-dryers/`|ranking|
|单品牌/产品评测|`/reviews/laifen/`|review|
|双品牌比较|`/comparisons/laifen-vs-dyson/`|comparison|
|发质推荐|`/hair-types/curly-hair/`|hair-type|
|知识指南|`/guides/how-long-does-a-hair-dryer-last/`|guide|
|栏目索引|`/reviews/`|index|
|研究方法/信任|`/how-we-test/`|methodology|
|政策长文|`/privacy-policy/`|policy|
|联系|`/contact/`|contact|
|编辑团队|`/authors/hair-dryer-lab-editorial/`|author|
|错误页|`/404.html`|404|

代码只有Base+Article等少量布局，表中按用户任务区分模板；不声称有12个独立代码模板。A还检查dual-voltage指南，B独立检查四页12视口及交互，见evidence报告。参考站只按实际成功加载画面描述。

## 已执行检查

- A独立视觉评审，B独立技术测量与detector，互不看对方结果；根代理汇总去重。
- B源扫描9条style warnings逐条归因，不把字体流行度、border形状当功能缺陷。
- B临时overlay四页注入成功，记录console与图像；8400服务已stop --keep-inject，未写entry。
- 实测Search无行为、菜单可开关/expanded更新、Escape未关闭；对比表头计算颜色1:1，CTA白字珊瑚3.4:1，部分辅助文字有色底4.4:1。
- 未执行订单、未修改商家站、未发送外部消息。没有新加analytics事件。

## 后续设计验收（未执行，不勾选为通过）

|门槛|执行方式|通过条件|
|---|---|---|
|方向原型|三代表页×三视口对照before|用户确认结构与视觉，不能只看首页|
|内容保护|全45 HTML逐URL导出文本/metadata/schema/链接差异|无未经批准的删除、改URL或事实变化|
|商业保护|产品ASIN/变体/merchant/href/rel/target快照比对|精确映射保持；所有购买入口有适用限制与披露|
|对比度|computed颜色+渲染背景，含hover/focus/active|普通文字≥4.5:1、大文字≥3:1、必要UI边界≥3:1|
|键盘|Tab/ShiftTab/Enter/Space/Escape全流程|跳过导航、焦点可见、不被sticky遮挡、菜单关闭归焦、表格可操作|
|移动|320/390/430/768/1440，真实触控补测|无页面级横滚；必要表格有提示、上下文与可操作滚动|
|缩放|200%文本、400%/320CSS重排|核心内容与功能无丢失，比较表合理例外单独记录|
|触控|尺寸/间隔测量+真机|主要行动建议44px；WCAG24px及其例外逐项判断|
|性能|生产预览Lighthouse多次、节流、资源瀑布、上线RUM|以基线比较；目标LCP≤2.5s/INP≤200ms/CLS≤0.1需现场75百分位验证|
|资源|图像尺寸、alt、加载策略、授权清单|首屏关键图优先，非首屏lazy；不裁掉关键附件、不伪造摄影|
|搜索|匹配/无结果/键盘/关闭|真实索引和状态，不能只画UI|
|SEO/GEO|crawl+sitemap+canonical+schema可见内容对照|现有可索引页面和语义证据保持，正文无需JS才可读|
|Tracking|本地禁发或测试配置，发布后验证|既有ID、触发和隐私策略不被改造误删；新增事件另审|

性能阈值为后续目标，不是本次已通过结果。未跑Lighthouse、现场CWV、NVDA/VoiceOver、物理设备、完整200%缩放及全部外部联盟目标；没有据此声称WCAG认证、性能达标或佣金映射全量验证。

## 交付检查与停止条件

六份根目录文档互相链接；before36图与manifest齐全；源码/src、dist、drafts、配置无修改；临时浏览器和审计服务关闭。用户批准方向后进入原型，不把批准方案自动解释为批准发布。最终实施建议命令顺序：harden → colorize → adapt → clarify → shape（已批准范围）→ audit/critique → polish（仅最终局部收尾，非本阶段）。

## 本次捕获的资源例外

comparison三个视口各两处同URL商品图naturalWidth为0：`31h2pGOqiAL._AC_US600_.jpg`。截图保持真实失败状态，不能宣称该图永久失效。其余代表截图未记录未加载图片。静态预览直接访问`/404.html`返回200是Python文件服务行为，生产错误路由状态本次未验证，后续需对不存在URL核验HTTP404。

`.impeccable/design.json`是现有体系的辅助记录，不代表批准新方向；与六份文档一起供后续设计使用。浏览器空间2、3、4均已关闭，临时4321/8400服务均已停止。
