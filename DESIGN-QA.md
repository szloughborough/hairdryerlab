> 发布验收更新2026-12-18：本轮网站内容9ca5b85已推送GitHub main并由Cloudflare成功部署。44个线上HTML与验收产物逐字节一致；sitemap、robots、搜索索引、HTTPS301、404及手机购买检查/最终FAQ通过。实际证据：reports/seo-followup-2026-12-17/production-verification.json。下方本地待发布文字为此前阶段记录。

# Current SEO follow-up QA — 2026-12-17

Branch codex/seo-followup-2026-12-17, baselinee6e6f55. Current artifact SHA-256: 9793658174896e42c4f82e5d6e4cd91964a7e621c855b9ae82d35d629077eb72. [Full implementation and actual checks](reports/seo-followup-2026-12-17/IMPLEMENTATION.md).

Strict build/HTML/SEO gates pass:45 HTML,44 exact sitemap URLs,43 FAQ pages/256 identical questions,25 commercial pages/284 original affiliate entrances. No original merchant triple or canonical removed.11 regression tests plus existing FAQ and analytics runtime checks pass.7 representative routes×3 viewports=21 current full-page PNGs,23 interaction assertions and3 additional mobile FAQ states reviewed; no whole-page overflow. [Capture manifest](screenshots/after/seo-followup-2026-12-17/capture.json), [interactions](screenshots/after/seo-followup-2026-12-17/all-interactions.json).

Only the authorized HTTPS setting changed in production: four live301/deep-path/query/404 checks passed. Website code/content is local and not deployed. Current manual evidence validates existing files and pixel hashes; stale or missing evidence cannot remain passed.63 advisories remain (metadata lengths/short existing answers). One inherited detector warning matches0 shipped nodes; reviewed without unrelated CSS changes. Fresh product facts, original raw-review revalidation, real devices, screen readers, field CWV, GA4 receipt and current GSC outcomes remain unverified.

Everything below is historical and does not validate this artifact.

---

> 最新发布记录（2026-12-17）：用户已授权发布；SEO代码b80e480已推送GitHub main并由Cloudflare成功部署。44个线上可索引HTML与验收产物逐字节一致，sitemap一致，404返回正确；Dreame手机实页无横向溢出，联盟入口及canonical保持。生产证据：reports/seo-2026-12-17/production-verification.json。以下未发布/提交阻断说明为历史记录。

# Current SEO implementation QA — 2026-12-17

本节对应分支codex/seo-skill-implementation-2026-12-17，代码/生产基线b072426，批准规划809dbee。当前产物SHA-256：3de5e0a7f1cdc475940075b742254b4ab89e638709f9c217d27a30fed86257ee。当前详细结果：[实施报告](reports/seo-2026-12-17/implementation-report.md)。未推送或部署。

- build:strict、published HTML gate与quality:audit通过：45 HTML、44精确sitemap URL、43 FAQ页/256问、25商业页/284联盟锚点。
- quality:test7项与现有FAQ/analytics运行时回归通过；真实构建破坏性负例拒绝缺失模块、空标题、禁题及过时人工证据。
- 10页×1440/768/390，30份完整截图；已实际查看首屏联系表和新末尾推荐区域，0横向溢出。长页图片经滚动等待后完成加载。完整证据与截图哈希见[screenshots/after/seo-2026-12-17/capture.json](screenshots/after/seo-2026-12-17/capture.json)。
- 14项真实交互通过，具体结果见[interactions.json](screenshots/after/seo-2026-12-17/interactions.json)：移动导航/Escape焦点、搜索、目录空状态及复原、跨类型导航、价格/品牌过滤空状态及重置、图表同步、详情及原文键盘展开、联盟入口属性。没有模拟外部联盟点击制造转化。
- canonical、商家href/rel/target与旧H2 ID无差异/丢失。原正文/介绍保留，仅批准的Laifen问题改写；保留7条FAQ例外。
- Impeccable4.13.8 layout视觉自审及机械扫描完成，扫描结果[]；独立代理启动审批超时，按技能fallback自行分开完成两轮检查，未伪称独立审核通过。
- 60项metadata长度建议保留为advisory；物理设备、读屏、field CWV、GA4平台收数及发布后GSC效果未测试。当前截图证明范围限于这10个代表页；未覆盖45页每一种展开状态。

以下为历史QA，不作为此次产物的验证证据。

---

# Design QA — 项目规则整改 2026-12-14

状态：内容提交 `303b074` 已完成本地实施与验证，2026-12-14 用户已授权 GitHub / Cloudflare 发布。本文件记录发布前验收，实时部署结果以 Cloudflare 构建记录为准。分支 `codex/project-rule-alignment`，生产回滚参照 `8ca58f9`（2026-12-12 最后确认发布版本，本轮没有重新发布）。此前 Phase 2 记录归档于 screenshots/evidence/DESIGN-QA-before-rules-2026-12-14.md，不将历史分数当作本轮通过证明。

## 自动检查

| 项目 | 当前结果 | 证据 |
|---|---|---|
| 构建与发布门禁 | build:strict 成功，45 HTML、错误0；门禁现在接入构建流程 | _scripts/build-strict.mjs、published_gate.py |
| 发布内容 | 43 篇旧稿检查通过；另有 1 篇未发布历史草稿失败，不纳入发布范围 | run_compliance_all.py、analysis/_compliance_all.txt |
| FAQ | 43 页、256 问，从可见正文生成；文本逐字匹配（仅空白归一化） | 发布 HTML gate |
| 商业保护 | 45 路由、title、canonical、284 个联盟 href/rel/target 保留 | rules-2026-12-14/invariants.json |
| 联盟归因 | 284/284 带 data-affiliate-link、ASIN 与 placement；非未知 ASIN | 发布 HTML gate |
| 八维目录 | 25 商业页 × 8 = 200 个记录，讨论位置与未知项明确 | deliverables/八维证据覆盖-2026-12-14.csv |
| HTML 完整性 | 单H1、单canonical、无重复ID、无内部断链/失效锚点、有意义图片alt | 发布 HTML gate |
| 内容处理单测 | FAQ 同段/分段、智能标点、正文段落边界、导语移动通过 | test_article_content.mjs |
| Analytics运行单测 | 两个生产域名初始化；localhost/IP/其他preview域名不初始化；无真实外部请求 | test_analytics_runtime.mjs |
| 技能检查 | Impeccable 4.13.8 对组件目录 detect 返回 []；不等同全站认证 | 本轮命令结果 |

## 浏览器与完整截图

8类受影响模板：首页、旅行指南、Laifen评测、Laifen-vs-Dyson比较、方法页、Reviews目录、联系页、作者页；1440/768/390 CSS视口，共24张完整PNG。见 screenshots/rules-2026-12-14/manifest.json。长页面按原始像素分片捕获、拼接，不缩放、不生成设计画面；固定文档宽度，避免全页截图隐藏滚动条导致重排。原始分片保留本地，不纳入版本库。

浏览器：Ego Chromium，DPR1、mobile:false；这不是实体手机触控或设备认证。24组合的document scrollWidth均不超过clientWidth；图片均完成且naturalWidth>0；本地 production analytics resource requests 为0。

已实际测试：

- 手机筛选器可展开；Under C$100 后图表与列表均为相同两个型号；叠加Dyson产生空结果；Reset恢复。
- 键盘Enter激活详情入口，打开卡内原生details并聚焦SUMMARY。
- 完整原导语可以在产品选择前展开，不依赖网络加载、不删除原文。
- 顶部卡片、正文、底部购买区分别产生roster/article-body/where-to-buy事件，准确ASIN保持一致；模拟时阻止外跳，未发真实联盟点击。
- 本地无gtag/clarity全局函数，无第三方统计脚本加载；390宽根字体200%压力检查无页面溢出（不是完整浏览器zoom认证）。

交互原始记录：screenshots/rules-2026-12-14/interactions.json。原生details在waitForFunction等待toggle完成后确认open=true，已将最终稳定状态写入交互记录；展开截图见intro-open-390.png。

## 获准变化和证据边界

仅修订8篇发布内容中无法履行的月度复核承诺及其updated日期；真实数据核对日期仍2026-10-02。FAQ schema改为从当前正文派生，对应原有FAQPage资格保持不变，没有新建Offer或aggregateRating。商家映射、产品数据、主关键词、标题与canonical不变。

八维目录的Discussion available仅表示存在相关章节，不代表结论充分、更不表示完成测量。未找到独立章节的项标为Not separately assessed；台架测量仍Not completed。覆盖CSV是内容位置与缺口清单，不是证据来源审计或实测完成证明。

GA4平台接收/关键事件设置、真实订单/佣金、物理设备触控、NVDA/VoiceOver、完整浏览器缩放、真实慢网Lighthouse和现场CWV尚未验证。本轮本地验收没有修改生产同意策略或进行账号端操作；随后用户已单独授权 GitHub / Cloudflare 发布；不承诺SEO或CRO提升。


## Skill-compliance maintenance — 2026-12-18 (latest local validation)

Branch `codex/skill-compliance-2026-12-18`, baseline `4a58f52`. User confirmed seven work items; local only. Artifact SHA256 `d6dc4bef3326ae3787d05ac3f92c7039c2364e1b5e7f98390ef872395775636b`.

- Strict build including published HTML and SEO quality gates passed:45 HTML,25 commercial,284 original affiliate anchors,88 Product entities with own images,43 FAQ pages/256 questions. Exact ordered merchant href/rel/target triples and canonicals preserved. Metadata/schema changes are in reports/skill-compliance-2026-12-18/metadata-schema-comparison.json.
- 27 draft files corrected and synchronized from deliverables/drafts. Group figures retained outside model-risk columns; current-data wording dated; existing FAQ provenance reconciled as editorial maintenance, not new research. Comparison table integrity checked in rendered HTML and browser.
- 6 representative routes ×1440/768/390 captured in screenshots/after/skill-compliance-2026-12-18; no document overflow in18 states. Inspected purchase desktop/mobile, guide mobile, AINA mobile, comparison tablet, travel desktop, inline disclosure and comparison-table mobile screenshots. Nine actual interaction assertions passed: menu/Escape focus, filter empty/reset with disclosure, model detail opening/focus, local disclosure destination, guide search empty/clear, unused legacy detector selector check. No affiliate clicks were generated.
- Regression:11 Python SEO cases + published-order regression +2 mutation cases passed. New gate checks nearby commission copy, article subject, own Product image, guide directory and orphan table rows.
- Impeccable4.13.8 clarify/craft-floor/polish used for scoped refinement. Detector ran once: inherited side-tab CSS warning; its selectors matched0 nodes on checked live DOM. Do not call detector fully clean.
-29 media records created; rights evidence pending, not inferred from availability. No image deleted or invented. Build passes are not a media-rights approval. Public email usability and tracking deployment checks intentionally excluded. Physical devices, screen readers, full-site200%zoom and field CWV remain untested. No production deployment.

Current evidence: reports/skill-compliance-2026-12-18/verification-summary.json and screenshots/after/skill-compliance-2026-12-18/capture.json. Historical screenshots do not validate this artifact.


## Homepage Hero — 2026-12-18 (latest local artifact)

Branch codex/home-hero-lifestyle-2026-12-18; baseline96f2b57. User requested generated imagery tied to audience/use cases and layout changes. Current artifact `da5117918f23432976720f729c3513760706bd905af57bf51ef36ef3ae603761`.

- New AI lifestyle scene depicts an everyday at-home hair routine, not a reviewed model, real customer or completed product test. Visible AI caption, informative alt, explicit dimensions, responsive640/1200 WebP,28,332/77,560 bytes. Original/prompt in assets/source; two generated scene records added to media-manifest without changing the29 pending legacy rights records.
- Hero DOM now intro/primary buying-guide CTA → image → full-width four-task navigation. Desktop two-column composition, phone single column and2-column task links. Primary CTA appears before the image on phones. Existing H1 and all page SEO/schema/merchant contracts match96f2b57 across45 HTML;284 sponsored anchors unchanged.
- Actual Chromium renders1440/768/390 captured and visually inspected: no document overflow; image decoded and caption present. Full-page and viewport screenshots belong to this artifact. Seven real browser assertions passed: primary CTA, hair anchor after native smooth-scroll settlement, travel, budget, comparison, menu Escape focus return and DOM order. No external affiliate clicks generated.
- Strict build including published/SEO gate passed.11 Python SEO tests, deterministic-order regression and2 published-contract mutation tests passed. Impeccable4.13.8 layout independent assessment + pre-edit mechanical scan; final changed-file detector reports only inherited unused side-border warning. No clean-detector or full accessibility certification claimed.
- Scope excludes email usability/tracking deployment, fresh product research, physical devices, screen readers and field CWV. No deployment. Previous broad screenshots remain historical; focused current evidence does not re-certify all article interactions.

Evidence: screenshots/after/home-hero-2026-12-18/capture.json and reports/home-hero-2026-12-18/preservation.json.


## Concrete Logo — 2026-12-18 (latest local artifact)

Branch codex/concrete-logo-2026-12-18; baselineab09fe1; current artifact `7f48144e26cf8fec89a47632b90ebe066da5ea08cf6127e167d7bff89de68bde`. User requested a more concrete logo matching product positioning and audience. Original SVG hair-dryer silhouette + airflow strands, shared Public Sans wordmark, green/berry. No generated product photography, reviewer identity, lab seal or certification claim. Header/footer now share BrandLogo; favicon PNG/ICO/Apple/manifest derive from the same authored SVG. Historical OG artwork unchanged.

- Strict build includes published HTML and SEO quality gates:45 HTML,25 commercial,284 sponsored anchors,88 Product entities,43 FAQ pages/256questions; no hard failures. Exact baseline comparison preserves H1/title/description/canonical/JSON-LD and all merchant triples across45 pages. Favicon references are the intended head change.
- Actual browser1440/768/390/320: no document overflow, header heights77/73/69/69px. Inspected header desktop/390, footer320 and high-resolution lockup. Seven interactions passed: header/footer home links from article, menu Escape focus, search open/Escape focus, accessible link names and favicon response. Current screenshots/evidence bind to this artifact, not prior captures.
-11 SEO Python tests + deterministic published-order regression +2 mutation tests passed. Updated image gate accepts explicitly decorative empty-alt/aria-hidden marks without allowing unlabeled meaningful images; mutation test verifies missing decorative declaration is rejected. Impeccable4.13.8 final detector retains the known inherited unused side-border CSS warning. No clean-detector claim.
- Original design/derivative provenance added to media-manifest; existing unresolved third-party product rights remain unresolved. Public email usability/tracking deployment excluded; no physical device, screen reader or field performance certification. No deployment.

Evidence: screenshots/after/concrete-logo-2026-12-18/capture.json and reports/concrete-logo-2026-12-18/preservation.json.
