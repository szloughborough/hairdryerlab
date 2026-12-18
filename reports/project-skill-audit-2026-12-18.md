# 项目技能符合性复核 — 2026-12-18

状态：仅审查，待用户确认。未修改站点、草稿、配置或生产环境。
基线：本地 codex/seo-followup-2026-12-17；线上页面为本次实际读取，不借用历史截图作为通过证据。

## 范围与依据

读取 PROJECT-RULES.md、PRODUCT.md、DESIGN.md，以及 affiliate-site-builder 的 SKILL、affiliate-links、page-templates、quality-contract、media-policy 和需求对照；核对 website-design-standards、website-seo-standards 的适用条款。项目的已批准路由、独立出版者口吻、历史价格和明确 Amazon.ca CTA 例外继续有效，不强行套用品牌商城模板。

按用户要求排除：公开联系邮箱可用性、数据跟踪部署验证。没有点击联盟链接制造归因，没有重新核验价格、库存或商家资格，没有运行付费调研。

实际浏览：首页、总榜、旅行选购、指南目录、AINA 单型号评测。一次误用 /reviews/dyson-hair-dryer/ 返回404，属于审查输入错误，不计作网站断链。正确既有目录使用 /reviews/dyson/ 等路径。本轮并非全站视觉验收。

证据位于 ../analysis/skill-audit-20261218/。browser.json 保存初步页面正文、购买入口、披露位置和 schema；aina.json 保存单型号页面正文及 schema。部分截图文件名包含390/mobile，但截图API实际重置为桌面，不能用于手机验收；仅 purchase-actual-390.png 由 CDP 明确以390宽捕获并实际查看。purchase-disclosure-desktop.png 为桌面证据。截图不能证明全部交互与无障碍通过。

## 待确认工作项

### P1-01 购买入口附近的佣金披露不完整

- 明确规则：affiliate-site-builder/references/page-templates.md「对外文案」要求：**“付费购买链接旁及披露页面保留清晰的佣金说明。”** affiliate-links.md 同时要求 sponsored 与清楚、合适位置的披露。不是只要求页脚有链接，也没有规定必须使用横幅或弹窗。
- 页面/组件：总榜、旅行页的 ProductRoster / AffiliateCTA。总榜有18个 sponsored 锚点；页首披露在约492px，首个入口约1693px（初步375布局测量）；首个产品整块仅有价格、零售商、购买条件，无佣金说明。390截图同样可见。旅行页12个入口，首个入口与披露相隔约928px。底部 Where to buy 已有明确佣金说明，不能误报整个网站完全没有披露。
- 影响：从锚点直接到列表或长页中途开始阅读的人，看不到商业关系，削弱知情购买与可信联盟点击。
- 工作：保留全文披露和页脚；为重复产品卡/正文内购买区设置就近短佣金说明与全文链接。紧密成组的按钮可共享清晰的组级说明；跨长段落不得只依赖遥远页首。逐类枚举所有入口，保持商家URL、归因参数、rel和target。
- 验收：每类入口在桌面/手机、锚点直达、筛选后都有可见就近说明；不可藏在折叠区。不要擅自发明“每个按钮都必须重复整段法律文案”。工作量：中。

### P1-02 群组投诉数据仍被外推到具体型号

- 依据：quality-contract 的未知值与证据边界；PRODUCT 禁止把评论研究冒充产品测试。
- 页面/证据：deliverables/drafts/best-hair-dryers.mdx:135、410、419；线上 FAQ/结论仍把约C$100 Laifen Air归入“over-C$120-equivalent quality band”，称投诉率从30.3%降到9.6%。best-dyson-alternatives-LAUNCH.mdx:183 也保留类似表述。
- 影响：旁边虽然写了具体型号寿命未知，正文仍暗示该型号有9.6%风险；用户据此比较可靠性，可能得到错误购买结论。
- 工作：保留原始群组数字、样本和推荐，但去掉未经支持的等效分组与型号风险推断；同时检查短结论、FAQ、正文、元描述及可见内容派生schema，不能只改共享提示。
- 验收：全量搜索同类语句，逐条记录保留依据或修正；明确投诉样本占比不是真实故障概率。工作量：中。

### P1-03 历史快照仍被描述为 current

- 规则：PROJECT-RULES 明确数据日期为2026-10-02，更新文章不等于重新采集。
- 证据：线上总榜 description/Article.description 为 “current Amazon.ca listing data”；草稿 best-hair-dryers.mdx:6、111；about.mdx:38、best-dyson-alternatives-LAUNCH.mdx:150、454 等亦保留 current。AINA 短结论仍直接用现在时描述BSR、月销量、唯一卖家和保修对手方。
- 影响：用户可能将历史销量、排名、卖家结构视为当前渠道保证，抵消日期标识的作用。
- 工作：历史指标明确关联快照日期；区分销量估计与实销量，卖家数量与售后合同主体，未重新核验的不作当前保证。不编造新价格或承诺定期刷新。
- 验收：页面、metadata、OG和schema口径一致，保留数字与来源；metadata变更单独保存前后对照。工作量：中。

### P2-04 指南目录混入法律和站务页面

- 规则：quality-contract 的搜索意图和相关内链，page-templates 的页面类型分工。
- 页面/组件：/guides/ → TopicDirectory；[...slug].astro 按整个 learn collection 取条目。
- 证据：线上17条，第一条About，之后有Affiliate Disclosure、Contact、Privacy、Terms、作者页，以及Reviews/Comparisons等其他目录；真正指南被穿插其中。browser.json 与 guides.html 可复核。
- 影响：用户寻找电压、功率、扩散器解释，先被站务条目打断；目录搜索与相关路径的业务含义模糊。
- 工作：以显式内容类型/路由清单选取指南，方法页按相关性单列；法律和作者页保留原URL及页脚入口。不要删除真实内容或为了SEO新建重复页面。
- 验收：目录仅展示符合标题承诺的内容，计数/空结果/清除搜索正确，指南有主题相关入链。工作量：小至中。

### P2-05 单型号评测没有输出文章主体schema

- 规则：quality-contract 要求schema与实际页面类型匹配。
- 页面/组件：/reviews/aina/；JsonLd.astro 的 isArticle 只认 Article/ItemList/HowTo，而草稿 schema 为 Review。
- 实际：aina.json 的 graph仅有Organization、WebSite、BreadcrumbList、作者Organization、FAQPage；没有文章主体。不能简单增加无依据Review评分来“修复”。
- 影响：机器可读文章标题、日期、作者主体关系不完整；不等于网站无法索引，也不保证补齐后获得富结果。
- 工作：明确编辑评测采用的Article映射；全量检查同类 schema: Review 草稿；保留无Offer/无虚构aggregateRating边界。
- 验收：逐页核对主体、canonical、日期与作者；留存schema变更比较。工作量：小至中。

### P2-06 已输出Product缺少自身图片

- 规则：website-seo-standards 明确每个输出Product具有匹配的绝对image；此项适用于本站已有实体，不要求新增商城变体体系。
- 页面/组件：总榜 ItemList / JsonLd.astro；Product映射只有name/brand/sku/url，无image。
- 影响：已有图片的产品实体信息缺失，代码验收未覆盖此技能要求。这不是“必须加报价/评分”或Google处罚诊断。
- 工作：按确切ASIN使用现有已批准图片映射，生成绝对地址；无合适素材时明确处理，不能换成相似型号。同步复核列表顺序语义，不能仅为通过检查随意改排名。
- 验收：遍历所有嵌套Product，图与可见型号一致，保留URL与排序。工作量：小。

### P2-07 补齐素材使用依据台账（待证据项）

- 规则：affiliate-site-builder/references/media-policy.md 要求 id/path/source_url/license_basis/review_status/kind，官方可访问不等于许可。
- 现状：仓库检索未找到 media-manifest；此前报告也明确图片授权未重新核验。不能据此断言所有图片侵权，也不能把“原有素材”自动标成已获授权。
- 工作：逐项关联产品图、Logo和使用依据；已有授权材料需整理关联，缺失项标为待提供。确实无许可依据的素材提出替代/停止展示方案，先由用户确认，不在本轮直接删除产品图。
- 验收：当前实际渲染素材全部有可审计记录，未知与已授权分开。工作量：整理中；外部证据依赖未知。

## 实施顺序建议

先做01–03，保障可信联盟点击和事实口径；再做04–06，完善导航和机器可读信息；07同步整理，不虚构授权结论。下一阶段在隔离codex分支实施，草稿修改经sync_content.py同步；增加针对本次缺口的published-HTML检查，完成实际桌面/手机和相关交互验证，记录当前产物证据。build:strict不是全部验收。

保持：现有URL、关键词映射、原商家链接和参数、真实产品数据；无授权不发布。本次未开展完整性能/读屏测试，不把未测项目写成通过；不将已批准的卡片历史约价、简单筛选、作者页等技能默认例外重新列为缺陷。
