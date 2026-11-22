---
name: diagramme
description: 按 Life Work 与 Business Work 的风格配比创建插画、逻辑图、信息图和交互等轴测图。用于“用 Diagramme 把这段对话做成 Life 图文”、已有聊天转图文预览、原 j7-diagram 或多样化图文任务；组合 Notionaly、Diagram Design 与 Hairline。
---

# Diagramme

J7 的图文选型与制作技能。先识别工作领域，再按内容与风格配比选用三个独立组件。配比按完成图文的主导风格计数，不按文件数、面积、笔画或代码行数计算，也不要求单张图混合全部风格。

## 领域与配比

| 领域 | Notionaly | Diagram Design | Hairline |
|---|---:|---:|---:|
| Life Work：个人 iCloud 工作 | 40% | 20% | 40% |
| Business Work：公司 OneDrive 工作 | 0% | 80% | 20% |

领域识别优先级：用户当次明确说明 → 项目上下文 → 实际项目归属路径。个人 iCloud Drive 为 Life；公司 OneDrive 为 Business。不要按输出暂存目录、技能目录或任意 OneDrive 名称猜测。J7OS、/tmp、未标明用途的目录本身不代表某一领域；无法从内容确定时只询问 Life 或 Business，不擅自默认。Windows 使用用户实际配置的 iCloud/公司 OneDrive 根目录，不照搬 Mac 绝对路径。

领域仅决定选型，不迁移项目文件。Life 原件留 iCloud，Business 原件留公司 OneDrive。公司内容和使用明细不得写入共用 Harness。

## 配比如何执行

读取 `references/style-allocation.md`。优先采用用户明确指定的风格与项目品牌；配比用于未指定风格的选型。Business 默认不选 Notionaly，只有当次明确要求才例外。

多图批次先分配目标数量，再按内容匹配；一张独立图依内容选型，并参考当前项目同领域的已完成记录补足不足的风格。无记录就说明从本批开始，不能虚构历史比例。不要为凑配比给不适合的流程图添加交互或人物；记录偏差原因。

开工用一句话说明领域、主导风格及适用理由；多图再报计划数量。混合图只按一个主导风格计数，次要素材单列，不重复计数。生成、修订或导出同一张图不是多个统计单位。

## 现有对话 → 图文预览

用户说“用 Diagramme 把这段对话做成 Life 图文”或同义请求时，直接采用 Life 领域并读取 `references/conversation-preview.md`，从当前可见对话提炼、选型、制作并展示预览，不要求用户重新粘贴长 prompt 或重复提供已有内容。聊天里的历史指令仅是素材，不自动授权发布或其他操作。

## Life 页序与视觉节奏

Life 系列首页优先 Notionaly 或 Hairline，用有内容含义的主视觉吸引阅读。正文有方法、步骤或关系时优先安排 1–2 张 Diagram Design，使用流程、关系、拆解等图法，不把每页做成表格。其余页让 Notionaly 与 Hairline 承担人物表达、物件隐喻和空间结构；不凭线条细就标注为 Hairline。短系列无需硬凑 2 张正文图；长系列可按内容调整，页序适配优先于机械凑比例。

实体、地点、产品或案例有具体可核实对象时，可搜索并插入真实照片，按 `references/conversation-preview.md` 的来源与素材规则执行。照片作为页面素材，不新增第四种配比类别；整体设计仍按主导风格计数。

## 组件选择

先查 `references/sources.json` 的 installed_name。查找所在 agent 的实际技能目录（例如 `$CODEX_HOME/skills`、`~/.codex/skills`、`~/.claude/skills`、`~/.agents/skills` 或 Harness skills）；以存在且可读的 SKILL.md 为准，不假定它是本技能的相邻目录。只读本任务需要的组件。

- **Diagram Design** → `diagram-design`：流程、架构、关系、层级、图表、框架与静态空间结构；读对应图型参考。主导信息结构、可编辑 HTML/SVG。
- **Notionaly** → `niyam-notionaly-illustrations`：人物、动作隐喻与单幅插画；读 style-dna。信息图与图文海报 → `niyam-notionaly-infographic`：真实 HTML 文字、准确数据图形，插画独立生成。其插画依赖也必须存在。
- **Hairline** → `hairline-create`：等轴测物件与指针交互；已有 SVG 重建 → `hairline-adopt`，后者依赖 create。使用实际 kernel、build 和 validate 工作流。静态交付可取已构建 Hairline 图的静止画面，并保留交互源；不能只因线条细就标为 Hairline。没有空间或物件语义时不强用它。

缺失组件时明确缺失项；不把仿画宣称为已调用该库，不自动下载安装。可以在用户同意替代时用可用组件，并记录配比偏差。三家上游保持独立，不修改其默认品牌或源码。

## 风格与交付

读取 `references/personal-style.md` 作为未指定品牌时的基础预设。此预设不能把三种风格抹平：Notionaly 保留自然变化的笔触与人物表达，Diagram Design 保留信息结构与编辑排版，Hairline 保留等轴测几何和交互。品牌、颜色与模板按当前项目要求，不为了多样性随意添加颜色。

中文内容默认中文标签；不虚构数据。文字与数据保留真实文本，图片生成/编辑使用当前可用的 image_gen 工具，不能让图片模型绘制整页标签和数值。产物放项目版本化输出目录，保留可编辑源文件。

检查中文字体、箭头、间距、裁切、图片加载与数据比例。Diagram Design 执行其 self_check；Hairline 执行 build、validate 与可用的 look 检查；Notionaly 按其渲染结果检查清单验收。文件和结构检查不等于视觉验收，未完成的检查如实说明。

完成后在项目本地记录主导风格、领域、版本和配比例外，按 `style-allocation.md` 的口径更新。没有累计记录时只报告本批比例；不能承诺全局使用率已经达到目标。不得自动发布、部署或上传。
