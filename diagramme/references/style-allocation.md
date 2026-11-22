# 风格配比与项目记录

目标来源：J7 于 2026-11-22 指定。Life 为 Notionaly 40%、Diagram Design 20%、Hairline 40%；Business 为 0%、80%、20%。这是主导风格的产出组合目标，不是随机选中的概率，也不是单图混合参数。

## 多图批次

统计单位是独立表达的一张图/一页图文；同一图的 HTML、SVG、PNG、修订版合计一次。先按总数乘权重，向下取整，再将剩余名额按小数余数从大到小分配；同余时按本领域表中较高权重优先，再按 Notionaly、Diagram Design、Hairline 排序。

- Life 10 张：4 Notionaly + 2 Diagram Design + 4 Hairline。
- Business 10 张：8 Diagram Design + 2 Hairline；5 张：4 + 1。
- Life 5 张：2 Notionaly + 1 Diagram Design + 2 Hairline；Life 3 张：各 1 张；不能因此声称实现了精确的 40/20/40。

Life 页序：首页优先 Notionaly 或 Hairline；讲具体内容的中间页通常用 1–2 张 Diagram Design。5 页可采用 Notionaly → Hairline → Diagram Design → Notionaly → Hairline，顺序随叙事调整。少量预览只代表已选样页，不能视作整组达标。

先检查内容能否支撑分配。可以调整题材表达使风格有实质作用；不改事实，不牺牲可读性。如果 Hairline 不适合本批内容或组件不可用，说明实际配比和原因，不虚假标注达标。

## 连续单图

若当前项目已有同领域完成记录，总数为 T，各风格已完成数为 c_i，下一张优先考虑 `weight_i * (T + 1) - c_i` 最大且适合内容的风格。权重为零的风格排除。明确风格或品牌要求优先，不让欠额覆盖用户要求。新项目没有历史时按内容适配优先，无需随机抽签。

各项目独立记录；除非已有获准的汇总，不宣称跨项目或跨设备总量准确。不得为全局统计读取并汇出公司内容。

## 轻量记录

优先复用项目已有产物清单；否则在当前输出目录建立 `diagramme-usage.json`，只在实际完成后更新，同一 artifact_id 替换而不追加修订版。示例结构：

```json
{
  "schema_version": 1,
  "scope": "current-project-only",
  "artifacts": [
    {
      "artifact_id": "example-01",
      "domain": "life",
      "primary_style": "notionaly",
      "secondary_styles": [],
      "version": "v1",
      "output": "example-01/index.html",
      "validation": "rendered-and-reviewed",
      "exception_reason": null
    }
  ]
}
```

领域为 life/business；主导风格为 notionaly/diagram-design/hairline。计划不记作完成，结构检查不写成 rendered-and-reviewed。混合图按读者体验的主导表达计一次；制作前先指定主导，不按调用次数判断。以上示例是结构说明，不是用户真实产物记录。
