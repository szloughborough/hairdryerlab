---
name: Hair Dryer Lab — Canadian buying desk
description: 已批准A选购工作台与C任务目录的Phase 2实现规范
colors:
  ink: "#203B35"
  ink-strong: "#152C26"
  paper: "#FFFFFF"
  wash: "#EDF4EF"
  text: "#222B28"
  muted: "#52645C"
  line: "#CEDAD3"
  action: "#963E47"
  action-hover: "#7C303A"
  focus: "#8C3545"
  positive: "#286449"
typography:
  display:
    fontFamily: "Public Sans, sans-serif"
    fontSize: "clamp(2rem, 3.8vw, 3.5rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.035em"
  body:
    fontFamily: "Public Sans, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Public Sans, sans-serif"
    fontSize: "13px"
    fontWeight: 600
rounded:
  sm: "4px"
  md: "4px"
  badge: "2px"
  pill: "999px"
spacing:
  s1: "4px"
  s2: "8px"
  s3: "12px"
  s4: "16px"
  s5: "24px"
  s6: "32px"
  s7: "48px"
  s8: "64px"
  s9: "96px"
components:
  button-primary:
    backgroundColor: "{colors.action}"
    textColor: "{colors.paper}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
  button-primary-hover:
    backgroundColor: "{colors.action-hover}"
    textColor: "{colors.paper}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "10px 20px"
  decision-summary:
    backgroundColor: "{colors.wash}"
    textColor: "{colors.ink}"
    padding: "24px 28px"
  badge:
    backgroundColor: "{colors.wash}"
    textColor: "{colors.ink}"
    rounded: "{rounded.badge}"
    padding: "3px 8px"
---

# Design System: Hair Dryer Lab

## Overview

2026-12-18 concrete identity: BrandLogo.astro is the shared header/footer home link. Authored /brand/hairdryer-mark.svg depicts a rounded hair-dryer body, tapered nozzle and three berry airflow strands; the icon is generic and does not reproduce any reviewed model. Public Sans two-line HAIR DRYER / LAB wordmark uses green/berry. Desktop mark54×48; phones45×40; logo link minimum48px high. Textual accessible name is “Hair Dryer Lab — home”; the adjacent mark is deliberately decorative to avoid duplicate naming. PNG/ICO/Apple/manifest icons derive from this same SVG; the SVG remains the source of truth. No laboratory/certification imagery or audience gender assumption.

**Creative North Star: "加拿大选购工作台"**

已批准的「加拿大选购工作台」结合任务目录：用清楚的行列关系帮助读者理解适配、排除条件和证据范围，再进入精确型号的商家链接。Public Sans、石墨绿、白纸和浅薄荷形成研究阅读表面；深莓红承担商业行动。

这是2026-12-12 Phase 2组件实现的现行记录，取代Phase 1待选提案。Phase 1原文件保留于 `screenshots/evidence/DESIGN-phase1.md`；方向合同见 `.impeccable/surfaces/decision-workbench.md`。首页为选购入口，商业文章为阅读与决策，指南和信任页为阅读。

**Key Characteristics:**
- Public Sans统一标题、正文和数字。
- 用分隔线、低圆角和对齐行组织候选。
- 适配与限制、研究状态、商业动作各自清楚可辨。

## Colors

石墨绿与薄荷负责阅读和研究层次，深莓红负责购买行动。

### Primary

- **Ink**：标题、导航、重要边界与数据组织；更深的 ink-strong 用于表单文字。
- **Action / Action Hover**：商业按钮常态与悬停；focus用于可见焦点。

### Neutral

- **Paper / Wash**：白色页面与浅薄荷信息区；text为正文，muted为说明，line为分隔线。
- **Positive**：沿用的正向分类语义色，不表示已通过实验室认证。

Frontmatter数值来自 `site/src/styles/global.css` 和其后加载的 `workbench.css`，不是候选色板。旧 `--hdl-navy` 等变量名已映射到当前色值；变量名不代表继续采用旧海军蓝。

## Typography

**Display / Body Fonts:** Public Sans, sans-serif。正常体可变字重100–900，Latin和Latin-ext两个自托管woff2、font-display:swap；授权位于 `site/public/fonts/public-sans/OFL.txt`。不新增字体服务请求。

### Hierarchy

- **Display**：默认H1使用frontmatter的流体字号；首页桌面38–66px、字距-.045em，≤760px为44px/1.05。
- **Headline**：H2为clamp(1.6rem,2.5vw,2.15rem)，700/1.25、字距-.025em。
- **Title**：H3为1.25rem、700/1.3、字距-.015em。
- **Body**：17px/1.65；文章导语19px/1.6，决策开篇导语17px。
- **Label**：主导航13px/600；元信息13px；badge12px。价格和研究数字使用tabular-nums。

商业页开篇H1为clamp(34px,3.2vw,48px)，≤760px为32px；正文小屏仍17px，H2为27px，H3为21px。摘要小屏14px用于紧凑适配说明，不替代正文尺寸。

## Layout

2026-12-18 homepage Hero refinement: desktop intro/primary buying-guide CTA at left, large AI lifestyle scene at right; full-width four-task navigation follows. Two-column Hero uses1240px max-width and64px column gap; tablet gap32px; phone uses one column,40px H1,4:3 scene and two-column task navigation. The DOM keeps title/CTA before image before tasks. Scene has visible AI caption and responsive640/1200 WebP, high fetch priority and explicit1200×800 dimensions. Existing page keywords, product shortlist and evidence modules remain. One illustrated person is not an audience demographic assertion.

2026-12-18 approved refinement: commercial buttons use a visible adjacent commission note and disclosure-page link inside the shared affiliate-action wrapper. Inline body buying links carry an inline commission note. Notes remain visible when product rows are filtered; they do not replace page-top or full-page disclosure. Guides directory lists actual /guides/* educational content, with legal/team navigation retained in the footer. No new visual world or palette.

样式加载顺序为fonts.css → global.css → workbench.css，后者覆盖旧容器和组件规则。全站wrap上限1280px、横向32px；文章shell上限1160px、横向32px，纯阅读shell和正文上限760px。比较wrap上限1120px。≤760px主要边距20px，≤370px文章shell16px。

首页上限1440px、横向48px。最终开篇为1.2fr/1fr两列任务区域、上限1080px、gap72px、上下48/40px；≤1100px gap32px，≤760px单列、gap24px、上下32px。候选短名单在开篇后，证据区在候选后，所有视口与DOM一致。证据区桌面三列、gap12px 32px、padding32px，≤1100px两列，≤760px单列、padding24px。桌面商业文章开篇为1.4fr/1fr、间距40px，适配摘要在右，手机按DOM顺序排在标题、披露与方法后。

Header bar上限1360px，14px 32px内边距、最小76px；≤1190px启用折叠菜单，最小70px；≤760px为10px 20px、最小68px；≥1700px上限1440px。文章段落最大75ch。保留4/8/12/16/24/32/48/64/96px基础间距，同时允许实际组件20/28/40/56/72px布局值。

## Elevation & Depth

以白纸、薄荷底和1px分隔线建立层次。摘要与候选列表顶部为2px石墨绿线；不以浮动卡片阴影组织核心选购区。

**Shadow Vocabulary**：遗留 `--shadow-soft: 0 1px 2px rgba(24, 49, 83, 0.04)` 保留在global.css；不是新工作台组件的主要层级手段。Header sticky/top:0/z-index:40；搜索区最大75vh并可滚动。

## Shapes

按钮、表单、披露和滚动表格采用4px圆角；badge为2px。候选行与目录由直线分隔。999px是遗留pill token，不要求把新标签改成胶囊。产品图object-fit:contain，不裁掉产品附件来填满容器。

## Components

- **Header + Search**：品牌SVG、主导航、Menu和Search；链接最小44px，小屏导航48px。增强后提供展开状态、Escape关闭和焦点返回；搜索按标题/描述匹配已发布索引，最多显示12条，并提供加载、无结果和错误状态。无脚本保留导航，隐藏搜索入口。
- **Buttons / Inputs**：商业CTA为深莓红白字、15px/700、10px 20px、最小46px；secondary透明底石墨绿边，hover转石墨绿白字。普通button/select最小44px，input最小46px、10px 14px。工作台声明focus-visible为3px focus色、offset4px；当前global.css中更高specificity的链接/button/summary规则保留2px action色、offset2px，input/select使用3px规则；按钮和CTA按下移动1px。当前没有独立disabled视觉变体，不能据此声称已实现。
- **DecisionSummary**：适合与避开条件，默认两列、24px 28px、gap32px；商业开篇右栏为纵向分区、24px，小屏16px。比较页使用对应条件标题，不以第一产品代替双方结论。
- **ProductRoster**：产品图、精确型号、历史Amazon.ca评分、推荐理由/Watch for、约价与卖家信息、Buying details和Check price。桌面176px/1fr/最少130px/150px、gap24px；≤1190px动作另起行；≤760px为120px图片+文字，行动保留在对应型号下。超过3件才显示增强过滤器，按历史价格及可用品牌过滤、Reset和role=status计数；无脚本显示全部产品。无结果提供恢复提示，待定联盟链接不显示购买CTA。第一购买动作前有14px、12px 16px浅薄荷retailer-check，提示核对型号、附件、电压、卖家、退货与保修。
- **DecisionMatrix**：定义列表按决策维度组织，150px标签列+候选列，单元重复型号身份；≤760px标签独行、候选值两列。使用厂家特征与历史价格口径说明，不冒充实测。长正文原表格仍保留真实th和可键盘聚焦横向滚动区域。
- **TopicDirectory**：已发布页面标题链接与说明，列表分隔；增强后显示本集合搜索、状态计数与无结果提示；无脚本保留全部条目。栏目原有正文和TOC完整保留在directory-background原生details中，summary为18px纵向padding，展开后保留24px底部间距。桌面搜索为label/input/status三列，≤760px单列。
- **Chapter navigation / research details**：原生details/summary，桌面目录两列、手机一列。研究评分和未完成台架指标收在可展开区，保留Not yet tested；评分注释13px。信息只折叠呈现，不删除。
- **Evidence / commerce**：日期badge、首段联盟披露、研究方法、样本限制、购买前核对项、Where to buy、方法/作者与相关文章各有语义位置；历史评分与本站研究评分分开。没有购物车、结账或新订阅服务。

CTA背景过渡为.15s ease；尊重prefers-reduced-motion，关闭smooth scroll和按钮transition/transform。forced-colors下保留控件与摘要边界。仅记录源码行为，不替代设备或辅助技术验收。

## Do's and Don'ts

### Do:

- **Do** 使用 Public Sans 自托管字体和 17px 正文，正文行高 1.65。
- **Do** 用 #203B35 标题、#EDF4EF 信息底色、#963E47 商业按钮，并保留可见键盘焦点。
- **Do** 把精确型号、约价口径、限制和证据状态放在购买动作附近。
- **Do** 保留语义标题、真实表头、原生表单与 details/summary；无脚本仍可阅读全部内容。

### Don't:

- **Don't** 将Phase 1的Manrope/Inter和珊瑚色当作现行规范。
- **Don't** 虚构实测、专家、总分、实时价格或可用功能。
- **Don't** 将历史Amazon.ca评分或评论失效时间写成本站测试分数或产品寿命。
- **Don't** 为缩短页面删除正文、证据范围、准确商家目的地或联盟披露。


## 2026-12-14 规则与组件补充（覆盖旧组件示例）

- 图像：列表桌面176px，平板144px，手机120px；object-fit:contain，使用已验证360w/600w来源。首页240px高，手机120px宽/200px高。
- 商业操作：View Amazon.ca price；roster、article-body、where-to-buy 的位置归因统一，保留原 href/rel/target。详情在卡内展开并聚焦 summary。
- 文章开篇：H1 → 短结论 → 日期/披露/方法 → 可展开的完整原导语 → 产品选择。固定90–110词不适用于短结论。
- 产品卡：图片/型号，适用方向、特定限制、电压状态，约价，明确商家动作。手机信息跨整行；价格/品牌筛选和研究价格图为原生details，手机默认折叠。
- 八维证据目录标记讨论所在章节与未独立评估项，不生成评分或虚构测量。
- FAQ 结构化数据由同一份渲染正文生成；具体规则与部署状态见 PROJECT-RULES.md、DESIGN-QA.md。


## Implemented semantic refinement — 2026-12-17

保持加拿大选购工作台的Public Sans、绿/莓配色和产品展示。公开H1/H2读取已确认的heading-plan；适配/避坑是视觉标签，使用段落而非主要文档标题；目录分组H2、条目H3。目录与多型号品牌介绍80–100词，单型号仍保留短结论。新跨类型推荐在两类目录main末尾，通过明确目的地文案与下划线链接引导。现有DOM锚点保持，长标题在390/768/1440实测换行。当前截图见screenshots/after/seo-2026-12-17，历史截图不作为本次验收。


## SEO follow-up component refinement — 2026-12-17

Maintain the approved identity. Article-opening shortcuts are descriptive native anchors with keyboard focus, not extra purchase CTAs. Canada buying guide shows four purchase checks before optional historical model examples; existing content and IDs remain. Six applicable directory/brand FAQs are the final main module, outside the reference disclosure. Source provenance is a native details disclosure; visible team bylines link the existing author identity. Current21 viewports and23 interactions are recorded under screenshots/after/seo-followup-2026-12-17; earlier imagery is historical.
