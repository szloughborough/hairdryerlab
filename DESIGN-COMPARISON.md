# Phase 2 — 组件改造与前后验证

本地实施版本，未push、未部署。生产基线为 `main` 的 `a003c47`；改造分支 `redesign/decision-workbench`。用户已批准方向A加拿大选购工作台、C任务目录，以及已确认的证据事实措辞更正。

## 最终处置

独立finish reviewer最终为 **ship（F05/F06限定修正范围）**：寿命导语已明确552条故障月份报告，方法/作者/FAQ与研究表统一93.1%和98ASIN含变体。原视觉评审与两轮限定复验记录均保留在finish-review.md；这是供用户审阅的本地完成状态，不是部署授权。临时浏览器与4321/8400审计服务已关闭。

## 实际改动

|顺序|组件／页面|Before|After|验证证据|
|---|---|---|---|---|
|1|Design tokens／字体|海军蓝／珊瑚、Manrope+Inter|石墨绿／薄荷／深莓红；自托管Public Sans变量字体；旧token别名兼容既有组件|DESIGN.md，fonts/public-sans含OFL；B颜色实测|
|2|Header／Navigation|390px约108px高、Logo受压、方法链接三行、Search无行为|390px约69px，单行等比品牌；方法移入菜单；真实静态索引搜索、结果计数、空/错误/重试状态，Esc归焦|milestones/header-home-checks.json，b/verdict-pass.json|
|3|Homepage Hero|双CTA、商品拼图、大型统计条|直接任务目录，预算／发质／旅行／品牌比较；候选先于研究说明；不使用实验室装饰|home三视口，before-after-home.png|
|4|商品推荐|重复大卡与空实测行|ProductRoster精确型号、约价、来源星级、已知卖家数、选择理由与限制；Swift旧款明确不推荐；保留真实商家链接|review/ranking，product-decisions.ts映射既有评测|
|5|分类／筛选|静态链接与文章式目录|真实预算/品牌过滤、计数、无匹配与Reset；四栏目新任务列表可查询，原目录全文默认收于details|component-checks.json、b/interactions evidence|
|6|比较|先出现单一品牌推荐，再堆通用模块|DecisionMatrix从原MDX比较表提取价格、电压、服务/热控等已存在维度，按精确型号并列；CRLF归一化防止Windows抽取空数据|comparison三视口，a/matrix-final-*|
|7|评测／Buying Guide|相同模块流水线先空测试再正文|适配摘要+差异与候选先行，购买核对紧邻首个CTA；测试计划与分类结论保留在展开区；原正文和商业信息保留|Article.astro，review/ranking/hair-type|
|8|移动适配|价格框240px最小宽撑开双列卡，表头不可读|minmax轨道、价格框可收缩；清楚表头、可聚焦滚动区域与提示；320px搜索图标仍有名称|browser-regression.json：45页×3宽度=135组合|
|9|一致性|不同任务共用同一种文章前置结构|目录／商业／比较／阅读按任务组合；保留统一导航、字体、按钮、数据与证据组件|contact-1440/768/390.png，DESIGN.md|
|10|Polish与回归|对比度、无效行为、空指标与证据措辞问题|修复已确认P1与终审限定P2；评分脚注13px；最后F05/F06统一552故障子样本、93.1%verified、98ASIN含变体|独立A/B＋finish-review.md及其Verdict Pass|

这不是只替换CSS：新增真实搜索索引与行为、ProductRoster/DecisionSummary/DecisionMatrix/TopicDirectory组件，Article按页面任务分支，目录和筛选具有可验证状态，首页与比较的DOM阅读顺序已改变。

## Critique：独立设计评审

Method: dual-agent，A `/root/design_review`、B `/root/technical_audit`，双方未读取对方本轮判断。后由根代理综合。最终另有无历史上下文的finish reviewer。

|准则|Before|After全评快照|
|---|---:|---:|
|状态可见|2|3|
|现实世界匹配|2|4|
|控制与自由|3|3|
|一致性|2|3|
|错误预防|2|3|
|识别而非记忆|2|3|
|效率|2|3|
|美观与极简|2|3|
|错误恢复|n/a|3|
|帮助与文档|3|3|
|合计|20/36|31/40|

新增搜索/筛选使错误恢复可评，分母不同，不能把原始分差当成同量表提升。共同9项为20/36→28/36（从快照排除新H9算得），仍是专家判断，不是用户测试或真实转化实验。A最后三项P2（购买核对、旧目录查询范围、手机证据顺序）已在同一评审者的限定Verdict Pass关闭；该局部复验没有重新打总分。

## Audit：独立技术审计

|维度|Before|After|
|---|---:|---:|
|Accessibility|2|3|
|Performance|3|3|
|Theming|3|3|
|Responsive|2|3|
|Implementation integrity|2|4|
|合计|12/20|16/20|

表头由1:1变为约12.08:1；主CTA由约3.4:1变为6.83:1；辅助文字白底约6.29:1、薄荷底约5.63:1。B最后一项P2评分脚注从11px改13px，并确认列表首图eager、后续lazy；限定复验后其范围内无开放P0/P1/P2。评分保留全评快照，不因局部补修自动加分。

`detect --json --changed`实际执行一次，3条side-tab风格warning：继承的引文结构、未被新文章使用的旧ProductHero、被覆盖的author-box规则。B已逐条归因，未把它们当作功能失败，也未在补修后重复detector。临时overlay四页实际运行并清理，不注入生产入口。`first-viewport`工具的主行动与首屏构图检查通过；其将真实历史C$50价格判为需要“sample”标签，属于已核验误报，未将真实数据标成虚构样例。

## SEO、商业与业务保护

- 45个HTML页面集合、全部title和canonical保持；每页一个H1，内部文件与片段链接检查无断链。
- 25个商业页的原有唯一联盟目的地、rel和target集合完整；重复位置调整不等于删除产品或商家。产品数据、联盟映射文件、Seo/JsonLd/Analytics组件保持。
- `site.ts`从ANALYTICS起的追踪与法律配置逐字保持；未新增行为追踪、未改变隐私开关。
- 元数据的theme-color随设计改变；涉及verified范围的描述作获准事实修正，对应FAQ与JSON-LD同步。其余结构化数据形状、产品身份和关键词映射保持。
- 原文章真源在drafts修正后同步，dist已重建。核心长文未为缩短页面而删除；索引正文与未测指标可展开访问。
- 新增样本口径回归断言，全部渲染页禁止“8,261 verified reviews”“98 models”“Models covered 98”这些错误口径。

机器结果：`regression.json`与`invariants.json`。`pnpm build:strict`成功；43篇已发布真源逐篇合规通过。原全量脚本还检查1篇`draft:true`旧稿，旧稿67个占位符FAIL不属于当前43篇发布范围；没有删除或伪装修复该未发布草稿。

## 浏览器与截图

- 12类代表页×1440/768/390，共36张完整after PNG与manifest；长图按2000px分段、原尺寸拼接，原始分片可追溯。
- 全45页另在1440/390/320检查，共135组合：无页面级横向溢出、每页一个H1、有主内容锚点和有名按钮。
- 搜索有匹配/无匹配/Esc、菜单Esc、筛选零结果/Reset、栏目查询/清空实际通过；控制性fetch故障模拟后显示恢复建议，恢复传输可重试；不存在的本地路径实际404。
- 768px字体加倍压力测试为B临时DOM测试，已恢复；不是浏览器原生缩放或读屏认证。
- 新截图未出现图片未加载记录；这不证明外部CDN未来可达或图片使用权已经核验。

代表390px页面高度：homepage 8974→6582，ranking 36306→约32038，review29657→约25541，comparison31032→约28457，index9580→约4382。高度是特定捕获状态的结果（例如details默认收起），不证明转化率提高，也不表示原文被删除。精确高度以最终manifest为准。

## 证据与限制

完整评审见 `screenshots/after/assessment-a.md`、`assessment-b.md`和`finish-review.md`。前两者保留中途问题与已关闭记录，不能把历史未修复段落误读为最终状态。

未完成真实消费者任务测试、物理iOS/Android、NVDA/VoiceOver、现场CWV和真实转化验证；不宣称WCAG认证、排名保证或商业提升比例。旧global兼容层仍存在，未来可在有独立回归保障时收敛。无push或部署；必须由用户确认最终界面后再讨论发布。

Questions skipped: 本阶段实施已获授权；当前交付供用户审查，不自动进入发布。

Impeccable本地历史已存`.impeccable/critique/2026-12-12T08-14-51Z__site-src-pages-index-astro.md`与对应audit路径；该文件目标首次运行，无趋势历史。临时报表文件已清理。
