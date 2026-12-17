# 线上 SEO 复审：affiliate-site-builder — 2026-12-17

结论：基础发布检查通过，但尚未完全覆盖技能规则。应优先处理协议归一、样本结论口径和自动验收缺口；FAQ位置、来源呈现和移动端导购入口随后优化。本次只读检查网站及Cloudflare设置，未修改生产、源码、链接或账号。以下是待确认工作项，不是已经实施的修改。

## 范围与证据

当前代码提交e6e6f555c0d072d1a465cc848650de18f1441f23。重新抓取44个批准URL及404、robots、sitemap、llms，全部44个HTML与本地已发布文件逐字节一致。浏览器实际访问6个代表页，在1440×1000、390×1000共12组视口下检查；FAQ展开状态额外截图。截图已查看。没有用上一轮截图替代本次检查，没有运行付费关键词研究。

证据目录：page-checklist.csv、measurements.json、requests.json、transport-and-assets.json、cloudflare-readonly.json、faq-placement.json、confirmed-claim-scope.json、gate-probes.json、browser.json、live-consistency.json、evidence-manifest.json及screenshots/。单页原始HTML保留于本地analysis/live-seo-2026-12-17（不纳入生产构建）。

依据：已实际读取affiliate-site-builder/SKILL.md、quality-contract、keyword-mapping、page-templates、internal-linking、technical-seo、content-qa、maintenance及product-detail-content；同时按PROJECT-RULES、PRODUCT、DESIGN处理现有站点例外。没有把技能的新站默认URL或Hostinger部署方式当作本站迁移要求。

## 已通过的项目

- 44个预期页面HTTP200；自定义不存在路径返回404；sitemap精确页集保留，不含404。
- 每个HTML一个H1与self canonical；44个Title、Description各自唯一；未发现意外noindex，robots不阻止主要内容抓取。
- 原published HTML gate对新抓取45份HTML通过：25商业页，284联盟入口，43FAQ页/256问与Schema相同；无站内目标/fragment错误。
- 8个适用页的80–100词介绍存在且紧接H1；3目录分别91/88/88词（按本次公开HTML分词）；5多型号评测按页测量见CSV。
- 发质目录末尾→2对比详情；对比目录末尾→卷发/旅行/预算详情，类型及目标正确。
- 从首页通过真实HTML链接可到全部批准页面，最大2跳；正文/原介绍上下文图中，除首页和作者档案外均有相关入链。不能把导航可达等同于每页都有足够强的正文内链。
- OG PNG、favicon、apple icon、字体等7个抽查资源均200，MIME类型正常。没有SVG OG图错误。
- 12组浏览器视口均未见整页横向溢出；本轮不是完整性能或无障碍认证。

## 待优化工作项

### A01 · P1 · HTTP未统一跳HTTPS；www和尾斜杠需单独处理

页面/组件：域名及Cloudflare边缘规则。证据：HTTP首页及/reviews/dreame/均200，无Location，HTML canonical指向HTTPS；Cloudflare只读查询确认always_use_https=off。www的HTTP/HTTPS连接失败，DNS记录查询无www记录。/reviews无尾斜杠返回307到/reviews/。

影响：HTTP继续提供副本，链接协议与访问体验不统一。canonical已有一定归一信号，不能据此声称Google已经选错canonical。www不在现有批准URL中，其缺失是入口完善项，并非主站宕机。

建议：先核对现有业务子域和证书，再开启适用的HTTP→HTTPS永久跳转；若要接收www流量，配置对应DNS/证书后永久跳转非www，保留完整路径和查询参数。固定尾斜杠规范可使用301/308，307本身不是抓取失败。不得新增重定向链、丢归因参数或误改商家链接。

收益/工作量/风险：统一入口与canonical信号；小；需要下一阶段明确Cloudflare配置修改范围，测试循环、深层路径、查询参数、404和证书。验收：HTTP深层页301/308一次到批准HTTPS URL，www按决定处理；正式URLs继续200。

### A02 · P1 · 将平台样本与价位分组外推成全国销量/品牌风险

页面：总榜、Dyson alternatives、Slopehill、AINA、Revlon、Conair等。精确段落和原锚点见confirmed-claim-scope.json。

- 总榜/alternatives称Slopehill是“best-selling … entire Canadian category”；Slopehill FAQ称“single highest-volume … in the country”；数据来源实际是Amazon.ca快照与样本，不能自动代表所有加拿大渠道。
- Revlon FAQ称“roughly12% of Canadian hair dryer unit sales”；需把市场范围限定为实际观测样本，保留数字并补来源/日期。
- Conair正文先承认30.3%是价位段统计，随即说“a Conair carries roughly three times the complaint rate”。分组关联不能直接推成每个品牌/型号的故障或投诉概率。
- Conair FAQ说Laifen或Dyson在干发速度上“will beat it”，而本站未完成计时实测。应区分厂家规格、评论主题与未验证的性能判断。

影响：削弱独立研究可信度，可能误导选购与联盟点击；这不是字数或关键词部署问题。没有据此认定原始数据伪造，也未重新验证所有产品事实。

建议：逐段补“在2026-10-02记录的Amazon.ca样本中”等真实范围、估计性质及分母；移除从价位段推导型号风险的结论。速度等未实测项只表达有证据的差异，不补造测量。FAQ正文和Schema同步，保留真实数据与旧ID。

收益/工作量/风险：提高证据可信度与决策质量；中；必须复核原研究文件，保护精确型号、数值与归因链接。验收：每个全国/领先/投诉比例判断都能对应同范围证据，不能用通用免责声明替代逐处修正。

### A03 · P1 · 自动质量门仍有可复现漏检

组件：_scripts/seo_quality.py、quality.config.json和负例测试。与线上公开内容分开：当前没有证据表明线上比较页写错双方；下面证明的是未来错误可被门禁放过。

实际只读探针/临时目录副本测试（未改源代码或dist）：

1. /comparisons/laifen-vs-dyson/的H2换成Shark vs Dyson specifications，meaningful_h2仍返回true：它只数任意两个品牌，未锁定本页Laifen+Dyson。
2. 卷发页H2只写Hair dryer features仍返回true，未保留curly限定。
3. Can I trust Laifen?未被声誉问题扫描识别；正则只适配品牌在trust前面的词序，且当前仅扫问题，未对答案做对应语义审阅。
4. 把人工证据路径改成不存在的JSON，artifact hash不变时状态仍passed；没有检查证据存在性/内容哈希。
5. 在临时副本删除/reviews/整块topic-directory，quality:audit仍passed、errors=[]，只把mobile记为not_tested；缺少必需模块/预期H2存在性校验。

此外当前没有执行FAQ最后位置、逐页研究绑定、适用答案长度等契约。以上解释了为何上一轮“自动检查通过”仍会留下本轮发现的遗漏；不能继续用该passed代表技能全部合格。

建议：把预期模块/标题集合、精确比较实体、场景限定词、可见/源/Schema问答、证据文件存在及哈希、页型FAQ位置和研究引用都纳入门禁，并增加对应真实破坏性负例。禁止靠给新错误增加宽松alias或例外让其通过。

收益/工作量/风险：防止后续内容与组件回归；中；技术规则须保留已批准例外，语义判断仍需人工复核。

### A04 · P2 · 6个适用页面FAQ没有位于Related之后

页面：/reviews/、/reviews/conair/、/reviews/dyson/、/reviews/laifen/、/reviews/remington/、/reviews/slopehill/。

证据：faq-placement.json的6项均faq_after_related=false；品牌FAQ后仍有Verdict、Where to buy、Related、Author等内容；/reviews/的FAQ还藏在Editorial standards目录折叠区。截图：screenshots/reviews-390-faq.png、reviews-laifen-390-faq.png。当前6页分别5/6/6/7/6/6问，Laifen7问为已批准例外，不应删问凑数。

技能page-templates§3.1要求这类FAQ在产品/品牌模块、相关指南和Related之后、footer之前，且只出现一次。项目并未批准位置例外。折叠内容仍在HTML，不能称其“不被抓取”；位置主要是技能履约和阅读结构问题，不是Google规定的排名因素。

建议：从正文提取同一FAQ节点到相应页面最终FAQ区域，保留旧ID/锚点与全部问答；最终渲染节点继续作为Schema唯一来源。目录参考资料可保持独立折叠，不把FAQ绑定在长参考目录中。仅适用这6页，不机械移动全部法律/指南FAQ。

收益/工作量/风险：更清楚的疑问收尾与模板一致性；中；重点回归FAQ顺序、单实例、目录锚点及Schema身份。

### A05 · P2 · FAQ选题/答案还需要语义复核与逐页来源绑定

证据：Conair、Remington、Revlon、Slopehill、Wavytalk仍有Is [brand] a good hair dryer brand?；这类笼统品牌评价应按技能声誉排除规则人工判断，不自动等同scam/legit违规。建议改为准确型号/用途/配置问题，保留有用事实。Laifen新问题已经中性，但答案仍以Unproven rather than unreliable起笔，仍沿用旧可靠性辩护框架，可改为直接说明样本时间、覆盖型号和长期数据缺口，避免仅换问题绕过规则。

未在当前草稿/集中数据找到faq_research或content_acceptance.question_research绑定。现有faq-selection.csv仅一条Laifen重写记录，仍写pending_review；历史Laifen关键词XLSX存在，但本轮未逐sheet核验，不能把它当作已覆盖全部页面的来源记录。不是断言所有历史问题从未研究。

建议：优先6个适用聚合/品牌页建立独立问题→现有事实依据→实际选题方式→采集日期/市场→审核记录。Ahrefs不可用如实注明“有来源的编辑补充”，不新增付费研究，不补造搜索量。当前适用页有4条答案37–39词，可按需要补条件/直接答案，但不为40词配方灌水；全站38条短答案不是38个硬错误，其他页型不套用该固定长度。

收益/工作量/风险：问答可追溯与更准确的用户任务；中；不得虚构查询、重复承诺品牌可靠性或无证据改写事实。

### A06 · P2 · 关键参数与原创研究的公开溯源不足

页面：25个商业页。正文内均未发现非联盟外部来源链接；现有精确商家入口和通用方法页并不等于没有来源，但无法便捷追溯每个电压/附件/售后判断及比例结论对应哪次核对。

建议：在影响购买的规格与判断旁增加简短、可展开的来源条目：精确型号、官网/说明书或实际listing、核对日期、配置、证据类型和冲突/未知状态。原创评论分析链接至可公开的方法及主题汇总/样本边界；不要公开用户身份或私密原始评论。只引用已核实内容，不把普通来源链接伪装成购买入口；联盟链接原样保留。

收益/工作量/风险：可信研究与易核查的决策；中到大，取决于已有资料；资料/权限不足保留缺口，不把厂商声明称实测。验收：核心结论有具体可用的证据入口，避免只有通用Research analysis徽章。

### A07 · P2 · 加拿大购买指南仍保留大量总榜式主体

页面：/best-hair-dryers/best-hair-dryer-canada/。Title/H1/主词已经按批准规划区分购买任务，但主体仍有四个Best hair dryer…型号排名H2、价比表及Best hair dryers in Canada: FAQ；真正的电压、渠道、售后章节在后面。与/best-hair-dryers/仍存在内容任务重叠风险；本轮没有新GSC证据，不能认定已发生或修复关键词互抢。

建议：保持原URL及批准主词，优先展示加拿大购买检查、零售渠道/卖家、型号配置、电压和售后条件；将原推荐段落重新定位成购买实例或次级参考，明确链接到总榜查看完整选型。保留原内容与锚点，不未经授权删段落、合并URL或重定向。

收益/工作量/风险：更贴合搜索落地任务，减少内部同质内容；中；需要重新评审内容顺序与metadata变化范围。

### A08 · P2 · 43页作者模块仍显示机器slug

证据：43个AuthorBox均显示hair-dryer-lab-editorial，而Schema已有Hair Dryer Lab Editorial Team；这些AuthorBox没有链接到既存作者档案。作者档案不是完全不可达（整体图可达），只是文章署名缺少直接入口。

建议：使用已有真实团队名称并链接现有作者URL，说明真实研究流程和责任主体。不创建虚构专家、资历、头像或证言。同步可见署名、Article.author和作者档案身份。

收益/工作量/风险：减少内部标识泄露，改善责任归属与信任路径；小；不把团队署名包装成实物测试资质。

### A09 · P2 · 手机首屏缺少明确的比较/型号快捷入口

证据：390×1000、默认未展开状态，Laifen第一个roster联盟入口距文档顶部约2041px，Dreame约1736px、加拿大购买页约1747px。Laifen首屏几乎被91词介绍、日期、披露和研究说明占满。该位置本身不证明转化低，也不要求联盟按钮必须在首屏。

建议：保留已批准80–100词品牌介绍，H1附近添加指向现有candidate-title的明确“查看型号比较”锚点；压缩重复方法/状态说明的视觉占用，保留披露、具体型号风险与研究限制。目录可提供“浏览评测/选择指南”快捷入口。用现有真实点击数据观察到达型号区和有效联盟点击，不新增虚假事件或承诺提升百分比。

收益/工作量/风险：让搜索用户更快进入决策；小到中；需重做移动交互/焦点/锚点和CRO测量，避免用重复购买按钮替代有效判断。

### A10 · P3 · 资料状态、标题范围和维护记录精细化

- Laifen Title63字符、description188字符，H1/Title仍有All Models/All6 Canadian Models绝对范围；宜改成“6 models covered/compared”明确样本。长度只是建议，优先准确表达，不机械全站凑50–60/150–160。
- 现有价格/评分快照2026-10-02，内容Updated2026-12-17：这两个日期有明确区分，应继续保持。下一阶段可按需求重核高商业价值页，不能只改更新时间或年份制造新鲜感。
- 原规划CSV的pending_planning_approval/pending_review字段仍作为历史快照存在；保留原件，同时生成与正式workflow一致的“当前已确认映射/问题状态视图”，不要把历史CSV当作未获授权的证据，也不悄悄改写历史记录。

收益/工作量/风险：减少范围和状态误解；小；涉及新事实时单独核验，不默认启动周期性监测。

## 优先执行顺序与验收

1. A01+A02：协议归一与高风险结论口径。Cloudflare规则修改需下一阶段明确授权；本次未修改任何设置。
2. A03：补足门禁和反例，然后以新门禁验收A04+A05，保证不会再次只修一张页面。
3. A06+A07：逐项来源与加拿大购买意图重排；保护现有SEO资产及商家链接。
4. A08+A09+A10：可见作者、手机决策入口、范围与维护状态；以实际用户行为验证收益。

每批先从草稿真源/共享组件修改，经同步、build:strict、扩展后的published HTML gate、真实浏览器与当前产物绑定QA。新一轮发布仍需适用授权；不能把本次“检查”自动解释为修改/部署。

## 不应作为遗漏强行重做的事项

- 不迁移到/products、/brands、/best-for，不改Cloudflare到Hostinger，不移除已批准统计、筛选、历史价格或明确Amazon.ca CTA。
- Laifen7问与单型号短结论为已批准例外，不删真实问题/核心内容凑模板。仅一张合法精确型号图时不复制/用AI伪造多图。
- 原始H2 ID里保留reliable-brand字样是保护现有锚点，不代表公开标题仍含旧问题，不应为“清词”破坏链接。
- 不在未实测情况下补分贝、重量、干发时间或总分。Google的高质量评测指导重视有用的原创证据，但不是补造实测的理由。

## 搜索平台说明与限制

Google官方将永久跳转视作canonical归一的重要信号；HTTP与HTTPS同时存在不自动构成垃圾内容或证明索引错误：
https://developers.google.com/search/docs/crawling-indexing/301-redirects
https://developers.google.com/search/docs/crawling-indexing/canonicalization

评测应提供可核验的原创依据、关键差异和有用资源：
https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews

本次读取Google当前更新记录：2026-05-07起FAQ富结果不再展示，2026-06-15移除对应文档。因此调整FAQ是为了用户任务和本项目技能契约，不应承诺Google FAQ富结果。也不应把llms.txt视作Google排名收益：
https://developers.google.com/search/updates

未检验：Google实际索引/选用canonical、当前GSC流量/查询变化、GA4账号收数、真实设备/读屏、CrUX或真实场景CWV、全部外部商家链接的最终售卖配置与图片授权。没有点击外部联盟购买入口，没有新购数据服务。报告中的P1/P2是项目工作优先级，不是Google处罚诊断。
