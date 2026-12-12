> Phase 1基线审查记录；Phase 2修复、最新分数与关闭状态见 [DESIGN-COMPARISON.md](DESIGN-COMPARISON.md)。历史问题段落不代表当前遗留。

Method: dual-agent (A: /root/design_review · B: /root/technical_audit)

# Hair Dryer Lab — Phase 1 设计与技术审查

目标：基线a003c47，`site/dist`本地实际渲染。日期2026-12-12。A/B隔离评估后汇总，源报告和原始截图留在screenshots/evidence。评分是专家启发式，不是用户测试或转化实验结果。

## Implementation Integrity Verdict

**需改造**：内容有品类专属性，视觉系统也基本统一，但各类任务复用同一前置模块链，未表达“选产品／比较两款／理解问题”的差别。不是因为用了Inter或圆角就判定AI生成；通用性来自结构相同、空指标占位和重复自我解释。无证据断言原作者是否用AI。

可确定的技术缺陷为不可读表头、低对比度和Search空操作。源detector仅报告9条风格warning（overused-font6、side-tab2、border-accent-on-rounded1）；它们都不能直接等同于用户缺陷。A独立看到表头问题，B通过computed颜色与overlay确认；两方也都发现Search、手机Header和测试承诺冲突。低对比度组合由B进一步补充。

## Critique — Design Health

|启发式|0–4|下一分主要依赖|
|---|---:|---|
|状态可见|2|F01 Search真实反馈|
|现实世界匹配|2|F04–06/F13证据口径|
|控制与自由|3|F03表格上下文与操作提示|
|一致性与标准|2|F02表头与F10任务模板|
|错误预防|2|F04/F08购买前限制|
|识别而非记忆|2|F02/F03/F10同屏差异|
|效率|2|F09/F11/F12减少绕行|
|美观与极简|2|F07/F09/F12去重复而不删事实|
|错误恢复|n/a|A范围为内容与外跳购买，无应用提交状态；另检查404，不套账号流程|
|帮助与文档|3|F04/F06/F08就地证据解释|
|总计|20/36|需要显著改善，非已完成UX认证|

## Audit — Technical Health

|维度|0–4|主要证据|
|---|---:|---|
|Accessibility|2|表头1:1、CTA3.4:1；已有focus和alt|
|Performance|3|静态HTML、本地字体、lazy图片；未测CWV|
|Theming|3|集中token；问题在颜色组合和局部硬编码|
|Responsive|2|手机头部拥挤、局部溢出待定位|
|Implementation Integrity|2|Search无行为，证据承诺矛盾|
|总计|12/20|Acceptable；显著整改，不代表性能或AA已通过|

综合去重18项：P0=0、P1=8、P2=10、P3=0。P1优先是阻碍阅读、有效操作或核心信任，不是字体个人偏好。F07在A报告中标题误标P2但总计一致，本综合按P2计。技术源报告保持原样，以下编号为统一追踪编号。

## 逐项诊断与改造建议

### F01 · P1 — Search空操作

- 页面/组件：全站Header。
- 证据：`Header.astro:34`只有button，`:39`起仅Menu监听；A点击无变化，B `b/interactions.json` searchUnchanged=true。
- 问题/体验：已知型号用户点搜索无任何反馈，可聚焦却不工作。
- 商业影响：高意图用户找不到内容，无法进入合适评测或购买路径。
- 改造：真实静态索引搜索，含结果、空结果建议、Esc关闭和归焦；实现前不放假控件。实施命令harden，非本阶段执行。

### F02 · P1 — 比较表头不可见

- 页面/组件：Reviews索引、dual-voltage指南、方法及所有`.cmp-table`。
- 证据：`global.css:170` th背景navy，`:546`文字再设navy；插件`:149`将Markdown表格套类；A `a-index-desktop-top.png`与`a-guide-desktop-mid.png`；B computed前景/背景均rgb(24,49,83)，1:1。
- 问题/体验：无法判断列的含义，比较失去上下文。WCAG1.4.3失败。
- 商业影响：产品差异、价格和研究依据不可读，直接阻断选购。
- 改造：显式深底白字或浅底深字，验证thead/tbody th全部状态。harden/audit。

### F03 · P2 — 手机索引表隐藏关键解释

- 页面/组件：`/reviews/`品牌目录表。
- 证据：`a-index-mobile-mid.png`第三列截到右侧；before/index-390.png；表格容器横滚。
- 问题/体验：读者左右滚动并记忆品牌，初始没有明确横滚提示。
- 商业影响：降低从栏目进入准确评测的效率。
- 改造：索引手机变品牌/型号列表；必要比较表保留语义table、型号上下文和滚动提示。adapt。

### F04 · P1 — 实测承诺与未实测状态冲突

- 页面/组件：首页Hero、Tested & Compared、方法说明。
- 证据：`index.astro:141/193` testing承诺，`:116/197/209`未测说明；before/home三视口和methodology截图。
- 问题/体验：评论研究被理解为已完成台架测试，后续看到Not yet tested产生落差。
- 商业影响：损害独立评测最核心的可信性。
- 改造：当前阶段用准确的评论研究承诺；明确已做/未做，保留未来实测计划。文案事实修正单独评审，metadata/schema同时核对。clarify。

### F05 · P1 — 5.5个月统计缺少就近分母

- 页面/组件：首页Proof、榜单导语。
- 证据：首页Median reported failure、榜单this category表述；方法正文限定552条报告故障月份的评论，见A F5和before/methodology截图。
- 问题/体验：易被读为所有吹风机的典型寿命，选择性故障评论不能支持该推断。
- 商业影响：以恐惧代替证据，弱化理性购买与方法权威。
- 改造：数字旁标552条故障月份报告范围、不是产品寿命测量及方法锚点；引导核对保修而非夸大失效。clarify，需研究口径审核。

### F06 · P1 — 8,261全部verified与93.1%冲突

- 页面/组件：商业文章来源行、首页Proof、方法FAQ。
- 证据：榜单/评测顶部Analysis of 8,261 verified Amazon.ca reviews，与首页93.1% verified purchases并存；`消费者关切与文章布局指南.md`样本表。
- 问题/体验：编辑核验和平台verified purchase混为一谈。
- 商业影响：可核查的数字矛盾削弱全站推荐可信度。
- 改造：统一总样本、已验证购买比例及含义；保留数值，不凭评审推算新数据。clarify。

### F07 · P2 — 空实测指标与商品展示重复

- 页面/组件：首页三商品卡、商业Article的LabTestCard/ProductHero/ProductPicks。
- 证据：`Article.astro`前置顺序；before/ranking-390高36,306px、review-390高29,657px；A ranking/comparison mid图。
- 问题/体验：缺测指标占主要位置，滚动很久却没有新增可比较信息。页面长度本身不是缺陷，重复低信息量才是。
- 商业影响：有效取舍、正文与购买依据曝光延后。
- 改造：保留未测事实，压成清楚证据状态条；有数据后再展开指标，把已知差异前置。distill。

### F08 · P2 — 购买入口早于适配风险

- 页面/组件：商业页ProductHero CTA，BestForSkipIf在其后。
- 证据：`Article.astro`顺序，`ProductHero.astro` CTA；A ranking desktop-top/mobile-mid。
- 问题/体验：尚未看见skip-if、卖家/电压/保修条件就能外跳。
- 商业影响：点击数量可能增加但质量和买后满意度受损。
- 改造：同一决策单元就近写主要限制与精确型号，CTA标明商家；适用时给购买前核对项。shape/clarify。

### F09 · P2 — 栏目索引套长文结构

- 页面/组件：Reviews/Guides等栏目页的Article+TOC。
- 证据：before/index-1440/390、A index-top；摘要/日期/目录/重复摘要后才到品牌入口。
- 问题/体验：来找文章的人先阅读“如何找文章”的文章。
- 商业影响：发现率和栏目导流效率下降。
- 改造：首屏直接可达品牌和任务分组，下方保留编辑说明/FAQ/原内容。shape/distill。

### F10 · P2 — 对比页先展示单一首选

- 页面/组件：Laifen vs Dyson的通用ProductHero与Top picks。
- 证据：before/comparison-1440/390、A comparison-top/mid；Article始终取products[0]。
- 问题/体验：没有双对象并列结论，需读者自行拼装比较。
- 商业影响：不满足vs搜索的快速判断任务，可能造成编辑偏置观感。
- 改造：按“选A如果／选B如果”并列，使用相同指标与变体，长论证随后。shape。

### F11 · P2 — 长目录抢占手机主阅读路径

- 页面/组件：方法16项、榜单14项、指南多项TOC。
- 证据：A trust-mobile-top/mid、before/methodology-390；`Toc.astro`。
- 问题/体验：大量抽象选项使读者在理解正文前先做导航判断。
- 商业影响：信任建立与指南导流延迟。
- 改造：摘要后给默认折叠Jump to，3–4任务组，桌面可保留完整侧栏；保持所有章节锚点。adapt/distill。

### F12 · P2 — 手机头部拥挤、字标受压

- 页面/组件：全站390px Header。
- 证据：before/home-390及B尺寸：header约108px、How We Test三行、logo约92×26；`global.css:82/100`。
- 问题/体验：固定头占过多可读空间，Logo压缩且操作拥挤。
- 商业影响：降低专业感与移动内容效率。
- 改造：单行等比Logo+44px菜单，方法入口进入菜单，需搜索时完整流程承载；不能仅缩小文字。adapt。

### F13 · P1 — 方法页“最常讨论”排名矛盾

- 页面/组件：方法与dual-voltage指南的统计叙述。
- 证据：方法同时列airflow1585、noise848，却说voltage785为single most-discussed；A F13。
- 问题/体验：核查者发现同页排序不成立；可能源于不同子集但页面未限定。
- 商业影响：研究方法权威受损，波及所有商业推荐。
- 改造：回原始研究核对口径，限定子集或纠正措辞；不自行编造替代数字。clarify，内容审核依赖。

### F14 · P2 — 需求标签落地与名称不匹配

- 页面/组件：首页Lightweight/Premium需求chips。
- 证据：`index.astro` NEEDS数组，两者均到普通`/best-hair-dryers/`，A F14。
- 问题/体验：标签像专题或筛选，落地却需重找。
- 商业影响：意图链断开，增加返回。
- 改造：链接已有明确条件章节锚点，或显示真实对应结果，不制造空专题URL。clarify/shape。

### F15 · P1 — 主CTA文字3.4:1

- 页面/组件：全站`.cta`白字珊瑚底。
- 证据：`global.css:324`、B overlay与computed，15px/600不属大文字。
- 问题/体验：低于普通文本4.5:1，WCAG1.4.3失败。
- 商业影响：关键购买操作识别与可访问性受损。
- 改造：更深按钮底或通过的深色字，四态实测；不得仅把字号加粗当作通过。colorize。

### F16 · P1 — 有色表面的辅助文字4.4:1

- 页面/组件：方法、证据、卡片辅助文字。
- 证据：secondary #66727A在ice #EAF3F7/部分浅灰表面，B overlay4.4:1；`global.css:17/408/570/596`。
- 问题/体验：证据边界最需要可读，却接近阈值以下；WCAG1.4.3。
- 商业影响：来源/限制被忽略，信任和决策质量受损。
- 改造：按表面定义深一档muted token，逐组合验证；不将白底secondary一律判错。colorize。

### F17 · P2 — 菜单Escape不关闭

- 页面/组件：移动Header菜单。
- 证据：B interactions expanded=true，Esc后仍true；Header只有click toggle。
- 问题/体验：键盘用户缺少常用退出方式；此非dialog，未直接判WCAG违规。
- 商业影响：小屏导航打断阅读，可能导致放弃。
- 改造：Esc关闭并归焦Menu，按需外点关闭；保留aria-expanded真实状态。harden。

### F18 · P2 — 商业文章手机轻微页面级横溢

- 页面/组件：榜单、评测、对比、发质模板，具体元素待定位。
- 证据：before/manifest在390视口、client常见375时scrollWidth385；B早次测到387；其他指南375。并非所有表格横滚都错误。
- 问题/体验：页面级水平漂移与表内滚动混在一起；不同测量受滚动条/加载影响，不能猜具体根因。
- 商业影响：阅读和点击稳定性下降。
- 改造：实施前定位溢出元素，修min-width/长文本/网格，而非全局overflow-x:hidden掩盖；保留表格局部滚动。adapt。

## 品牌、构图、字体、色彩与图片结论

品牌：已有名字、色彩和方法体系，但缺少可识别的选型机制；品牌应由“怎样帮助选择”体现。AI模板化风险是商业页统一流水线和同款圆角卡片，不是单个字体名称。构图：首页研究数字早于消费任务、文章空测试早于真实差异。字体：正文可读、自托管值得保留；需区分证据/结果/编辑长文角色，不用再多加一款装饰字解决层级。色彩：对比度修复优先于风格争论。图片：真实产品图能识别型号，但同图重复与附件拼图不等于编辑摄影；没有使用权和实测，不得制造实验室/真人使用证据。性能：静态架构和lazy优势保留，外部商品图、analytics与字体预算需要后续测量。

## 认知负荷、情绪与用户路径

A的8项清单7项未通过：单一焦点、分块、层级、逐项决策、选择数量、工作记忆、渐进披露；相关分组通过。该阈值为启发式，不能把“超过4链接”机械判定违规。首页8需求、方法16目录、榜单14目录需按任务分组。应降低的是重复/记忆成本，不能删掉消费者必须知道的电压、售后和证据限制。

新手Jordan理解约价与发质，但实测矛盾让其迟疑；手机Casey受Header、空指标和横向表格影响；核查者Riley会发现样本与排名矛盾。来自真实内容的附加情境：约C$100的加拿大替换买家需核对卖家/保修，跨国旅行买家需核对具体型号电压；不是人口统计画像或真实访谈。

情绪从“看起来专业”升到“有具体推荐”，随后被Not yet tested与惊人失效数字拉低；最后的购买点击需要的是“我知道适合谁和要核对什么”，而非再次重复本站自述。

## 值得保留

加元与本地渠道、直率verdict和Best for/Skip if、如实标未测、日期/佣金披露、语义表格/导航、可见focus、自托管字体、静态HTML与跨文内链。改造要让这些资产更易读、更近于决策点。

## 建议顺序

P1 harden（Search/表头）→ colorize（按钮/证据文字）→ clarify（证据事实核对）；P2 adapt（Header/溢出/表格）→ shape/distill（批准方向的任务模板）→重新audit/critique→最后局部polish。命令只是后续实施建议，本阶段未执行修复。

## Run Notes

独立A=/root/design_review，B=/root/technical_audit；ignore不存在。source detector实际扫描site/src；9条不是9项缺陷。B四页overlay注入成功并记录104个初次日志项，不等于104独立问题；console通过wrapper收集，未宣称完整无错误。viewport检查与detector执行宽度不同，不冒称逐宽度重跑。B8400服务已stop --keep-inject，浏览器已关闭。主评审before36全页图、参考图另存；无生产入口注入。主服务收尾停止方式为结束记录的命令会话44754（Ctrl+C）。截图分片与原始脚本为可追溯证据保留，不当作待清理垃圾。

实际执行 `critique-storage slug .` 返回 `no stable slug for input`（非零），按critique指令跳过该次历史快照与趋势持久化，不手写slug、不重试；本根目录报告与原始A/B证据完整保留。原始A/B报告包含原始编号，综合问题计数按此文件去重。实际视口、图片状态、物理设备/读屏/性能限制详见DESIGN-QA.md。

Questions skipped: 用户要求在Phase1全部交付后统一选择方向；最终确认问题置于交付回复，不在审查途中提前批准实施。
