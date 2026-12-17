# Hair Dryer Lab — Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

面向加拿大、使用英语搜索的吹风机消费者。主要任务是按预算、发质、噪音、重量、附件和旅行电压选型，在 Laifen、Dyson、Shark、Dreame 等产品间理解取舍。新手需要清楚的适用与不适用说明；已有候选产品的读者需要快速核对型号、兼容性和购买渠道。以上来自现有内容和信息架构，不是已完成的用户访谈。移动端占比、年龄、性别与实际转化率未知，不虚构。

## Product Purpose

独立的多品牌导购与评测出版网站，通过搜索流量、内容内链和联盟购买链接获得佣金。不是品牌直营电商，也不是 SaaS。2026-12-12 用户确认：本轮主要目标为提升选购效率与可信联盟点击，品牌允许重新设计。

## Positioning

加拿大本地购买语境（C$、Amazon.ca、渠道、电压、售后），结合评论主题编码、商品资料和明确标记的证据类型解释取舍。仓库声称分析 8,261 条评论、覆盖 98 个 ASIN（含变体）、93.1% verified purchases；不能把全部样本称为 verified，也不能把 98 ASIN 自动称为 98 独立机型。

## Operating Context

搜索入口 → 对应榜单／评测／比较／发质／指南页面 → 阅读简明结论和适用条件 → 核对证据、具体型号与限制 → 查看零售商当前价格。首页与栏目聚合帮助探索；方法、编辑政策、作者、披露页支撑信任。用户可能直接落入深层内容页，不能假设已读首页。

## Capabilities and Constraints

- Astro 5 静态站；`site/dist` 已提交并由根目录 `wrangler.jsonc` 部署到 Cloudflare Workers。
- 文章唯一编辑真源为 `deliverables/drafts/*.mdx`，同步至 `site/src/content` 再构建。Phase 2已批准完整组件实施及已识别事实文案修正；编辑真源修改需同步内容并构建，不将生成内容误作独立编辑真源。
- 保留全部 URL、关键词映射、标题与描述、canonical、JSON-LD、核心正文、产品数据与精确变体、联盟链接、tracking 和现有业务行为。
- 现有 GA4、Clarity、站长验证配置在 `site/src/data/site.ts`；本阶段不更改。
- 无购物车、结账或账号功能；Newsletter 未启用，不以订阅为本轮目标。Phase 2已实现已发布索引搜索、集合内搜索、候选历史价位/品牌过滤；无脚本仍可阅读导航和全部条目。
- en-CA 已上线；法语只存在于历史规划，不将 `/fr/` 写为现有能力。

## Brand Commitments

名称 Hair Dryer Lab、独立多品牌编辑立场、如实披露佣金和研究限制。历史视觉规范位于 `deliverables/品牌规范-HairDryerLab-v1.0.md`，是现状证据；用户已确认A「加拿大选购工作台」结合C任务目录，并批准Phase 2完整组件落地；当前规范见 DESIGN.md，Phase 1待选记录保留为历史。不得虚构实验室实测、专家资历、用户证言或购买紧迫感。

## Evidence on Hand

- README、`deliverables/消费者关切与文章布局指南.md`、现有 MDX 与产品数据；原始评论研究并未在此次重新验证。
- 指南记录样本偏差：适合分析主题，不可把样本星级当作平台总体星级；评论报告的失效时间不能当作产品寿命实验结论。
- 当前未完成台架测试，实测指标应标为 Not yet tested，不能估算。
- 现有图片主要外链 Amazon CDN；自有产品摄影、图片使用权范围和真实作者资料待业务补齐。
- 历史 SEO 策略含旧路由与收入估算，只作为历史研究；现行 URL 以代码和 dist 为准，不继承其流量或佣金数字为当前事实。

## Product Principles

1. 先解释“适合谁、为何选择、何时不买”，再引导商业点击。
2. 证据状态和推荐结论必须相邻，评论分析、厂家数据与实测分开。
3. 编辑排序不由佣金决定；消费者必须能辨认购买链接目的地。
4. 保持搜索落地页自足；设计升级不破坏现有内容与 URL 资产。
5. 衡量转化质量，避免以虚假按钮、重复 CTA 或隐瞒限制换点击。

## Success and Measurement

拟议指标：商业页合格联盟点击率、产品比较／适配信息使用率、到首次有效选型结论的时间、内部导流到商业页的比例。以现有 analytics 能力盘点后定义事件；目前无基线，不承诺提升百分比。结合跳出后的任务访谈判断“快速离开”是否已完成任务。

## SEO and GEO

保留索引、导航与主题集群、站点地图、robots、llms.txt、语义 HTML 和可抓取正文。回答前置，比较按同一指标，表格保留真实表头，事实旁标证据类型、时间与范围。GEO 指生成式搜索理解与引用能力，不保证 AI 引用或排名。用户已批准纠正已识别的事实文案问题；事实修正须同时检查metadata／schema和研究口径，保留原有精确型号及链接映射。

## Accessibility & Inclusion

本轮审计目标为 WCAG 2.2 AA；触控建议 44px，不能把所有小于 44px 的链接直接判定为 AA 违规。检查键盘、200% 缩放、可见焦点、对比度、移动表格和减少动态效果。物理设备、屏幕阅读器与真实慢网需在实施验收补测。

## Open Decisions

视觉方向与Phase 2组件实施已确认，无需重新选择提案。实际受众构成、流量与点击基线、图片授权、作者资料、邮箱可达性和未来实测计划尚未核验；设备、屏幕阅读器与真实慢网验收不因桌面截图完成而视为通过。


## 2026-12-14 执行裁决

PROJECT-RULES.md与AGENTS.md是规则入口。数据快照仍2026-10-02；不承诺尚未建立的月度复核。生产上次确认版本8ca58f9；规则整改内容303b074已完成本地验收，2026-12-14用户随后授权GitHub/Cloudflare发布，部署结果以Cloudflare构建记录为准。首屏采用简短结论与可展开原导语，FAQ从实际正文派生；八维未知项必须明确，不假装完成实测。原开放的真实设备、邮箱、版权、GA4接收及同意政策验证仍待业务证据。


## Approved SEO refinement — 2026-12-17

用户确认809dbee规划后，原URL全部保留。总榜主词best hair dryer保持；加拿大渠道/电压/售后页改以buying a hair dryer in Canada承接独立购买任务，旧主词保留为次级词。首页主词hair dryers canada，三个已识别H1部署缺口及限定metadata按批准清单修改。44索引页不变，没有迁移或扩建；SEO效果仍待发布后的真实数据观察。详见reports/seo-2026-12-17/implementation-report.md。


## Confirmed live-audit follow-up — 2026-12-17

Scoped maintenance corrects sample/country/model inference and makes purchase checks, source limitations, questions and author identity easier to find. Existing data and product references remain historical2026-10-02; evidence binding is not fresh fact collection. Direct model navigation supports informed affiliate actions without repeated buy-only destinations. HTTPS protocol correction is live; component/content work remains local pending a new release instruction. No current GSC or CRO uplift is established.


## Follow-up release verified — 2026-12-18

The owner explicitly requested GitHub/Cloudflare publishing. SEO follow-up content9ca5b85 is live;44 public HTML files and discovery resources match the accepted artifact. See reports/seo-followup-2026-12-17/production-verification.json. Earlier local-only scope is historical; no ranking or CRO uplift has been established.
