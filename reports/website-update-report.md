> 发布验收更新2026-12-18：本轮网站内容9ca5b85已推送GitHub main并由Cloudflare成功部署。44个线上HTML与验收产物逐字节一致；sitemap、robots、搜索索引、HTTPS301、404及手机购买检查/最终FAQ通过。实际证据：reports/seo-followup-2026-12-17/production-verification.json。下方本地待发布文字为此前阶段记录。

> 当前整改（2026-12-17）：用户已确认线上复审清单，本地优化与验收完成；HTTPS301已生效，网站代码尚未发布。详见[本轮实施与证据](seo-followup-2026-12-17/IMPLEMENTATION.md)。下方为审查/旧发布历史。

> 最新只读复审（2026-12-17）：线上affiliate-site-builder规则复查发现10组待优化工作项，尚未修改/发布。详见[线上复审与待确认清单](seo-live-audit-2026-12-17/AUDIT.md)。下方为此前实施与发布历史。

> 最新发布记录（2026-12-17）：用户已授权发布；SEO代码b80e480已推送GitHub main并由Cloudflare成功部署。44个线上可索引HTML与验收产物逐字节一致，sitemap一致，404返回正确；Dreame手机实页无横向溢出，联盟入口及canonical保持。生产证据：reports/seo-2026-12-17/production-verification.json。以下未发布/提交阻断说明为历史记录。

# 当前状态 — 2026-12-17

用户已确认下列规划；本地实现与验收已完成，未推送/部署。当前结果见 [实施与验收报告](seo-2026-12-17/implementation-report.md)。以下为保留的原规划记录。

# Hair Dryer Lab — Affiliate Site Builder SEO 应用方案

日期：2026-12-17。状态：**SEO规划已形成，等待人工确认；尚未修改网站代码、草稿或部署。**

本轮依据用户指定的 affiliate-site-builder，读取 requirements-v1、keyword-mapping、site-architecture、internal-linking、page-templates、technical-seo、quality-contract、maintenance 及 product-detail-content。现有项目从提交 `b072426` 建立分支 `codex/seo-skill-plan-2026-12-17`。不重新初始化、不复制新站模板覆盖项目。

## 1. 采用与保留

| 应用的SEO策略 | 本站落地方式 |
|---|---|
| 一种核心任务主要对应一个URL | 先明确总榜与加拿大购买指南分工；所有现有URL保留 |
| 关键词→公开H1/H2部署计划 | 对45个HTML页面建立计划，44个可索引URL输出关键词映射；包含当前/拟定H1、H2模块key、变体理由、当前H3和保留的fragment ID |
| 分类规则按页型启用 | 按实际内容区分需求目录、对比目录、多型号品牌评测、单型号研究页及信息指南，不用一个字数/FAQ数量规则套全站 |
| 目录页跨类型导流 | `/hair-types/`→已有对比详情；`/comparisons/`→已有发质/旅行/预算指南；不足3篇时按实际数量展示 |
| 可运行质量契约 | 批准后将heading plan与quality.config接入现有Astro及published_gate；共同校验计划、实际HTML、词项/实体与sitemap精确集合 |
| 排除品牌声誉式FAQ | 重写命中的品牌信誉问题；保留产品寿命、故障、型号限制、售后与安全事实 |
| 来源与审批绑定 | 无数据的volume/KD留空，保留原始GSC导出时间范围，计划和实现分别审批、重新绑定构建哈希 |

以下已批准的本站行为作为适配例外保留：现有 `/reviews/`、`/best-hair-dryers/`、`/comparisons/`、`/hair-types/`、`/guides/` URL体系；Cloudflare Workers；独立研究口吻和来源/佣金披露；明确Amazon.ca联盟CTA；历史约价及日期；现有已授权统计；简洁筛选。不会为匹配模板而新增 `/products/`、`/brands/`、`/best-for/`，或移除既有作者/编辑政策页面。

## 2. 已确认的具体差距

### P1 — 主关键词与H1有3处部署缺口

| 页面 | 当前关键词 / H1 | 拟定H1 |
|---|---|---|
| `/reviews/dreame/` | `dreame hair dryer review` / Dreame Pocket Pro Review | Dreame Hair Dryer Review: Pocket Pro Research for Canada |
| `/best-hair-dryers/fast-drying/` | `high speed hair dryer` / Best Fast-Drying Hair Dryer | High-Speed Hair Dryers: Fast-Drying Options for Canada |
| `/guides/how-many-watts/` | `hair dryer wattage` / How Many Watts Does a Hair Dryer Need? | Hair Dryer Wattage: How Many Watts Do You Need? |

前三页保留既有主关键词，改写明确其内容范围：Dreame页只评估现有Pocket Pro，不暗示已覆盖全部型号；高速页不暗示做过计时测量。

### P1 — 总榜与加拿大购买页存在潜在任务重叠

目前 `/best-hair-dryers/` 与 `/best-hair-dryers/best-hair-dryer-canada/` 都使用“Best Hair Dryers in Canada”式H1。现有数据不足以证明两页已发生GSC关键词互抢，不能仅凭标题作此结论。

建议保持URL和核心内容，但明确分工：

- `/best-hair-dryers/`：继续承接选型、推荐和产品取舍，保留 `best hair dryer`。
- `/best-hair-dryers/best-hair-dryer-canada/`：聚焦加拿大零售渠道、电压、售后和购买检查。拟定主词 `buying a hair dryer in Canada`，H1为 **Buying a Hair Dryer in Canada: Retailers, Voltage and Warranty**；旧主词保留为相关词，不删除URL、不进行重定向。
- 两页相互链接，分别说明“看型号推荐”和“核对加拿大购买条件”的去向。

这是本方案中明确需要确认的关键词映射调整，尚未应用。首页也有拟定的宽泛品类发现词 `hair dryers canada` 和H1 **Compare Hair Dryers in Canada**；不让首页复制整篇总榜。首页既有映射缺少独立可追溯记录，该新条目标为待确认，不倒推成历史已批准词。

### P1 — 标题计划尚未接入实际模板

已盘点567个当前H2入口（包含正文、共享模块、目录卡片和工具性标题），形成138项拟改写；这些是**未应用的计划**，不是已经验收的语义通过结果。

重点示例：

- Models at a glance → **Compare travel hair dryers**；统一组件按单复数、品牌/场景上下文生成，不能拼接所有关键词。
- Where to buy → 对应页面明确的型号/品类购买渠道标题。
- Who should buy Laifen → **When to choose Laifen over Dyson**，保留比较双方。
- What a plug adapter cannot fix → **Why a plug adapter cannot fix hair dryer voltage**。
- The 5.5-month figure → 在标题中同时写清hair dryer、样本和局限，避免把差评样本描述为产品典型寿命。

目录卡片现用H2时，调整为分组H2之下的H3。适合/不适合、任务导航等工具标签不作为主要H2。真实产品名不机械重复长尾词。原fragment ID保留，避免标题改写使现有内链失效。

### P2 — 目录介绍与推荐按页型实施

- `/reviews/`：品牌/型号研究入口，加入80–100英文词的独立介绍；不能把长介绍塞进meta description。
- `/hair-types/`：需求目录。80–100词介绍后按发质/用途组织，最后仅推荐已发布的2篇品牌对比，不补同类型凑数。
- `/comparisons/`：80–100词介绍，清晰展示现有两篇对比；最后引导卷发、旅行与C$150预算指南。
- 多型号品牌评测页按品牌内容启用介绍/5–6问目标；单型号研究页保持短摘要和确切型号语义，不套用聚合页字数/问数。没有多张核准素材时继续单图，不伪造图库。
- 场景、科普、法律、作者、404等使用各自规则，不自动添加FAQ。

新介绍应整合现有短结论，首句直答；原有事实和完整研究背景保留，避免新增一段重复摘要把购买模块继续往下推。此项涉及既有短结论规范的适用例外，明确列入待确认范围。

### P2 — FAQ声誉表达与来源

实际渲染FAQ中命中1项：`/reviews/laifen/` 的 **Is Laifen a reliable brand?**。

拟改为 **What long-term ownership evidence is available for Laifen hair dryers?**。回答保留现有评论数据、上市时间和长期样本不足等限制；不保证品牌声誉或产品可靠性。其他若干品牌页的相似H2也在heading plan中改为长期使用证据的中性标题。

这属于用户指定skill的编辑选题规则，不是Google禁止“可靠性”这个词。正常型号故障、温控、安全、保修或适配问题继续保留。新FAQ需要真实问题来源；当前没有执行Ahrefs查询，不将编辑问题称为高搜索量问题。

### P2 — 内链与长度建议

已将导航可达性和正文/相关推荐入链分开统计。具体新增或重排见 internal-link-plan.csv；已存在的正文链接只保留或调整位置，不重复堆链。跨类型限制适用于目录末尾的指南推荐区，不删除全文中合理的同类型链接。

现有sitemap的44个可索引URL与批准页集一致，无遗漏或额外URL。发现26页标题长度、35页描述长度不在50–60/150–160建议范围；均列为建议，不能按长度一刀切改写法律页或清晰标题。

## 3. 顺序、收益、工作量和风险

| 顺序 | 范围 | 预期收益 | 工作量 | 风险与控制 |
|---|---|---|---|---|
| 1 | 计划/配置/验证适配 | 避免文档要求与渲染结果两张皮 | 中 | 现有工程并非skill模板；沿用Astro与现有gate，不覆盖初始化 |
| 2 | 3个H1缺口及对应H2、首页/购买页意图分工 | 标题更贴合目标问题，减少重复任务 | 中 | 搜索展示可能波动；逐页记录旧/新词、标题、metadata，不改URL |
| 3 | 3个目录介绍、分组层级及跨类型推荐 | 减少用户找下一步页面的成本 | 中 | 移动首屏变长；合并短结论并重新渲染检查 |
| 4 | FAQ中性重框及品牌内容规则 | 符合选题纪律，保留真实产品局限 | 小—中 | 不能为了合规淡化风险或编造正面回答 |
| 5 | 全集回归与新QA | 检查计划与实际H1/H2、Schema、内链是否一致 | 中 | 当前截图不证明未来实施完成；改后重建并绑定新产物哈希 |

第一批优先代表页：Dreame、高速干发、瓦数指南、总榜/加拿大购买页、Reviews/Comparisons/Hair Types目录及Laifen。先验证共享模板，再覆盖其消费者，不一次性盲改138个标题。

## 4. 数据与工具边界

- 使用用户提供的 `hairdryerlab.ca-Performance-on-Search-2026-12-12.xlsx`。实际数据截止2026-12-10，站点日维度30点击/4,475展示；不能评价12月14日发布效果。查询与页面维度不是关联表，不推断具体查询落在哪个页面。
- GSC Wizard中的 `sc-domain:hairdryerlab.ca` 为readable=true、activated=false。没有擅自激活、隐藏其他站点、调用其性能数据或变更账号设置。
- 已发现Ahrefs插件可用但未安装，未执行关键词量、KD或questions查询；CSV中volume/difficulty留空。
- 原skill workflow命令位于模板脚本目录，当前运行缺少其yaml依赖；现有站点也没有该模板的site-brief/site.config/workflow-state结构。只运行了只读template-diff和失败的status探测；未运行或伪报approve/quality:audit/quality:test。报告内workflow-state是**本站规划的适配记录**，approvals为空，不声称原生helper已完成审批。
- 模板差异6项different、56项missing，多数是另一套工程数据结构，不把它们全部认定为必须修复的站点缺陷。
- 本轮无UI/内容实施，因此没有新浏览器视觉验收；现有截图仍只证明之前版本。

## 5. 产物与审批

目录：`reports/seo-2026-12-17/`。

- `keyword-url-map-current.csv` / `keyword-url-map.csv`：44个现有/拟定映射，保留来源和空指标。
- `heading-plan.json` / `heading-review.csv`：45页计划、当前H3及所有H2入口的处理理由。
- `internal-link-plan.csv` / `internal-link-inventory.json`：具体推荐位置、目标、当前是否已有及独立的上下文入链统计。
- `faq-selection.csv`、`metadata-review.csv`、`metadata-plan.csv`、`expected-sitemap.txt`。
- `quality.config.proposed.json`：**尚未生效**的按页型规则与本站例外。
- `current-seo-audit.json`：当前静态产物哈希、已验证项、按新契约的缺口、建议与未测试项；`plan-consistency.json`仅验证规划文件集合、目标词和链接，不冒充实施验收。
- `workflow-state.json`：planning / completed-awaiting-review，无批准记录。
- `gsc-historical-pages.csv` / `gsc-historical-source.json`：旧导出来源与局限。

需要确认的是本方案的关键词/标题分工、目录介绍与交叉推荐、FAQ中性重框及验收适配。确认后再实施并提交新QA；本轮不修改生产页面、不推送或部署。

## 参考依据

Google建议把用户使用的词放在标题、主标题和其他描述性位置；标题应清楚、准确地描述内容。参考 [Search Essentials](https://developers.google.com/search/docs/essentials) 与 [Title links](https://developers.google.com/search/docs/appearance/title-link)。具体页型字数、FAQ数量和heading_plan字段是本skill/项目的执行契约，不是Google通用排名阈值。

内容应以读者任务和可靠信息为先，不能靠机械重复关键词替代内容价值。参考 [People-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)。本轮网页搜索用于有限意图抽样，不是定位于Google Canada的排名监测，也不产生搜索量或KD。
