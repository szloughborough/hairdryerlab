---
name: Hair Dryer Lab — incumbent system
description: 现有实现记录；目标视觉方向未确认
colors:
  navy: "#183153"
  ice: "#EAF3F7"
  background: "#FAFAF8"
  text: "#202427"
  secondary: "#66727A"
  accent: "#E85D4A"
  positive: "#27745B"
  border: "#DDE3E6"
  white: "#FFFFFF"
typography:
  heading:
    fontFamily: "Manrope, sans-serif"
    fontSize: "48px"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  body:
    fontFamily: "Inter, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.7
rounded:
  sm: "8px"
  md: "12px"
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
---

# Design System: Hair Dryer Lab

## Overview

**状态：现有规范已提取；目标规范待用户选择。** Frontmatter 只描述 `site/src/styles/global.css` 中已存在的 token，不是新设计许可。品牌 v1.0 为历史规范，用户已允许重设视觉，但本阶段不替换生产规范。记录日期 2026-12-12，基线提交 a003c47。

现状可描述为“冷静的消费研究资料站”（审查者描述，未作为新品牌命名确认）：海军蓝标题、冰蓝信息区、珊瑚色购买按钮、白色圆角卡片。首页为 Persuade/选型入口；商业内容为 Read + 决策；指南和政策为 Read。界面应围绕证据阅读和产品取舍，不能套 SaaS 的功能营销结构。

**待确认目标**：A「加拿大选购工作台」（推荐）、B「头发日常编辑部」、C「便携选购手册」。完整区别见 DESIGN-REFERENCES.md。方案确认前，所有目标字体、配色、构图均为提案，禁止作为实施 token 自动使用。

## Colors

### 现有规范

Navy 为标题与导航，ice 为信息底色，background 为页面底，secondary 为辅助文字，accent 为 CTA 和焦点，positive 为正向分类，border 为分隔线。主按钮白字／珊瑚底组合需实测对比度，不能因它是品牌色而豁免。来源：global.css:8–28、324 起。

### 待确认目标

A：石墨 #203B35、白 #FFFFFF、浅薄荷 #EDF4EF、深莓红 #963E47（仅商业行动）、正文 #222B28。B：茄紫 #432A48、淡紫 #F1EAF3、白 #FFFFFF、深青 #146457；用编辑分栏和真实发型画面塑造情境。C：群青 #203C78、浅黄 #FFF2A6、白 #FFFFFF、墨黑 #20252D；通过页签、索引和对比折页表达选择路径。颜色均未作四态可访问性验收，不是已通过规范。

## Typography

### 现有规范

自托管 Manrope 600–800 与 Inter 400–600，4 个 woff2、Latin/Latin-ext 子集、font-display:swap。正文 17/1.7，H1 48/1.15，H2 34/1.25，H3 24/1.3；首页和移动端局部覆盖。文章 780px 宽度包含内边距，比较页 1080px、全站容器 1200px。

### 待确认目标

A：Public Sans 标题与正文，数据以 tabular-nums；突出行列关系，不以巨型数字制造权威。B：Bitter 编辑标题 + Source Sans 3 正文，产品型号和价格仍用清晰无衬线。C：Archivo 的标题与常规正文，紧凑标题、宽松解释行，不全站大写。三套均需验证授权、自托管子集、字重与加载预算。正文目标 17–18px、60–75字符阅读行，390px 不缩小正文换取一屏装下。

## Layout

### 现有规范

global.css 中 4/8/12/16/24/32/48/64/96px 间距；主导航 ≤900px 折叠；商品预览三列，≤900px 两列、≤560px 一列；ProductHero ≤660px 单列。首页还有1024/640px断点。文章布局无独立按任务划分的模板。

### 待确认目标

A：桌面12列，左侧任务入口、中央2–3候选、右侧短证据摘要；商业页摘要与比较先出现，文章随后；手机一次一组决策，保留对应型号和购买行动。B：开篇围绕日常痛点与发质，产品与编辑说明交错，完整比较收在独立清晰章节。C：首页是任务目录，商业页是“结论→条件→二选一→来源”的线性手册；桌面以边栏页签定位，手机以章节跳转定位。三方案不共用一个换皮版 hero + 三卡片骨架。

## Elevation & Depth

现状仅 `0 1px 2px rgba(24,49,83,.04)` 轻阴影，以底色和边框分区。目标 A 用行底色/边界建立数据对齐；B 用图片和实色编辑栏建立层次；C 用索引色块和章节标记建立层次，不用假3D产品或玻璃面板。

## Shapes

现状8px小圆角、12px卡片、胶囊标签。A 提案2–4px对比行与清楚网格，标签不模拟认证章；B 提案大图搭窄标题栏，少量8px容器；C 提案方形页签、折页式分区、局部圆角触控按钮。按信息作用定义形状，避免每段都装进同一种卡片。

## Components

### 现有组件

Header：logo、五主栏目、方法链接和 Search，sticky。Article：面包屑、H1、verdict、日期、披露、ProductHero、BestForSkipIf、LabTestCard、CategoryRatings、ProductPicks、TOC、正文、Where to buy、方法、相关文章、作者。组件顺序见 `site/src/layouts/Article.astro`。

CTA：`.cta`，12px 24px padding、8px圆角；primary 珊瑚底白字，secondary透明底蓝边。焦点2px珊瑚 outline，offset2px。商品图 contain、固定来源图；表格外层横向滚动；Newsletter关闭真实表单。FAQ 使用 details/summary。现有组件不应误写为已实现筛选、比较选择器或站内搜索。

### 待确认目标

A 首批组件：DecisionSummary（适合／避开／理由／证据状态）、ProductRow（精确型号/约价/关键差异/商家）、ComparisonMatrix（同一指标对齐）、EvidenceNote（类型/范围/日期）、按语义分类的 TOC。B 首批组件为发质情境入口、编辑产品配对、使用差异图解；C 为任务目录、二选一条件条、章节导航。购买组件一律复用真实产品和链接映射。

## Do's and Don'ts

### Do:

- **Do** 保留证据边界、数据日期、联盟披露与精确型号；把推荐理由放到商业动作附近。
- **Do** 在批准目标方向后，先设计首页、一个评测和一个比较页原型，三视口审查后再推广。
- **Do** 将测量结果和待测项区分，缺少数据时保留诚实状态，调整其呈现密度而非填数。

### Don't:

- **Don't** 将本文件提案颜色直接替换现有 token；本阶段尚未批准方向。
- **Don't** 使用虚构实测、数字总分、假倒计时、假专家、假购物车或不可工作的筛选控件。
- **Don't** 将品牌站规范中的“隐藏来源”套在独立导购站；本项目证据披露优先。
- **Don't** 改 URL、SEO、联盟/分析配置或删除正文与产品商业信息来获得更短页面。
